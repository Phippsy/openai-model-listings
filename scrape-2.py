#!/usr/bin/env python3
"""
Scrapes Azure Foundry / Azure OpenAI model availability from Microsoft Learn
and emits a single unified JSON structure:

[
  {
    "region": "australiaeast",
    "availability_type": "Global Standard",
    "model_name": "gpt-5.1 , 2025-11-13",
    "is_available": true
  },
  ...
]

Two source pages are scraped and merged:

1. Azure OpenAI region availability (transposed layout: model rows, region cols):
   https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/
     models-sold-directly-by-azure-region-availability

2. Partner Foundry Models availability (region rows, model cols):
   https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-models/concepts/
     models-sold-directly-by-azure

Designed for downstream UI filtering / search.
"""

from __future__ import annotations

import json
import re
from typing import Dict, List, Tuple

import requests
from bs4 import BeautifulSoup, Tag

AOAI_URL = (
    "https://learn.microsoft.com/en-us/azure/foundry/foundry-models/"
    "concepts/models-sold-directly-by-azure-region-availability"
)

PARTNERS_URL = (
    "https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-models/"
    "concepts/models-sold-directly-by-azure"
)

HEADERS = {"User-Agent": "Mozilla/5.0"}

# Mapping from section h2 id on the AOAI page to the availability_type label
# used in the UI / deployment-definitions.json.
AOAI_SECTION_TO_TYPE: Dict[str, str] = {
    "global-standard": "Global Standard",
    "data-zone-standard": "Data Zone Standard",
    "standardregional": "Standard",
    "global-provisioned-managed": "Global Provisioned managed",
    "data-zone-provisioned-managed": "Data Zone Provisioned managed",
    "regional-provisioned-managed": "Provisioned managed",
    "global-batch": "Global Batch",
    "data-zone-batch": "Data Zone Batch",
}


def fetch(url: str) -> BeautifulSoup:
    resp = requests.get(url, headers=HEADERS, timeout=60)
    resp.raise_for_status()
    resp.encoding = "utf-8"
    return BeautifulSoup(resp.text, "html.parser")


def is_available(cell_text: str) -> bool:
    # Check for checkmark emoji (✅) or its mangled encoding
    return "✅" in cell_text or "\x9c" in cell_text or "✔" in cell_text


def _tables_in_section(h2: Tag) -> List[Tag]:
    tables: List[Tag] = []
    for sib in h2.find_all_next():
        if sib.name == "h2":
            break
        if sib.name == "table":
            tables.append(sib)
    return tables


def extract_aoai(soup: BeautifulSoup) -> List[Dict]:
    """New OpenAI region-availability page.

    Each deployment-type section (h2) contains 1..4 tables (regions split by
    geography). Column layout: Model | Version | region1 | region2 | ...
    """
    results: List[Dict] = []
    for section_id, availability_type in AOAI_SECTION_TO_TYPE.items():
        h2 = soup.find("h2", id=section_id)
        if h2 is None:
            continue
        for table in _tables_in_section(h2):
            thead = table.find("thead")
            tbody = table.find("tbody")
            if not thead or not tbody:
                continue
            headers = [th.get_text(" ", strip=True) for th in thead.find_all("th")]
            if len(headers) < 3:
                continue
            # headers[0]='Model', headers[1]='Version', headers[2:]=regions
            regions = headers[2:]
            for row in tbody.find_all("tr"):
                cells = row.find_all(["th", "td"])
                if len(cells) < len(headers):
                    continue
                model = cells[0].get_text(" ", strip=True)
                version = cells[1].get_text(" ", strip=True)
                if not model:
                    continue
                model_name = f"{model} , {version}" if version else model
                for region, cell in zip(regions, cells[2:]):
                    results.append(
                        {
                            "region": region,
                            "availability_type": availability_type,
                            "model_name": model_name,
                            "is_available": is_available(
                                cell.get_text(" ", strip=True)
                            ),
                        }
                    )
    return results


def _normalize_partner_type(title: str) -> str:
    return re.sub(
        r"\s+model availability\s*$", "", title.strip(), flags=re.IGNORECASE
    )


def extract_partners(soup: BeautifulSoup) -> List[Dict]:
    """Partner models page (region rows, model columns)."""
    results: List[Dict] = []
    for heading in soup.find_all(re.compile(r"^h[1-6]$")):
        heading_text = heading.get_text(" ", strip=True)
        if not heading_text.lower().endswith("model availability"):
            continue
        availability_type = _normalize_partner_type(heading_text)

        table = heading.find_next("table")
        if not table:
            continue
        thead = table.find("thead")
        tbody = table.find("tbody")
        if not thead or not tbody:
            continue
        headers = [th.get_text(" ", strip=True) for th in thead.find_all("th")]
        if len(headers) < 2:
            continue
        model_headers = headers[1:]
        for row in tbody.find_all("tr"):
            cells = row.find_all(["th", "td"])
            if len(cells) < len(headers):
                continue
            region = cells[0].get_text(" ", strip=True)
            for model_header, cell in zip(model_headers, cells[1:]):
                results.append(
                    {
                        "region": region,
                        "availability_type": availability_type,
                        "model_name": model_header,
                        "is_available": is_available(
                            cell.get_text(" ", strip=True)
                        ),
                    }
                )
    return results


def _dedupe(records: List[Dict]) -> List[Dict]:
    """Collapse duplicate (region, availability_type, model_name) tuples,
    preferring is_available=True if any source marks it available."""
    seen: Dict[Tuple[str, str, str], Dict] = {}
    for r in records:
        key = (r["region"], r["availability_type"], r["model_name"])
        if key in seen:
            seen[key]["is_available"] = seen[key]["is_available"] or r["is_available"]
        else:
            seen[key] = dict(r)
    return list(seen.values())


def main() -> None:
    print(f"Fetching Azure OpenAI availability from {AOAI_URL}")
    aoai_records = extract_aoai(fetch(AOAI_URL))
    print(f"  parsed {len(aoai_records)} OpenAI records")

    print(f"Fetching partner model availability from {PARTNERS_URL}")
    partner_records = extract_partners(fetch(PARTNERS_URL))
    print(f"  parsed {len(partner_records)} partner records")

    combined = _dedupe(aoai_records + partner_records)

    output_file = "model-availability.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(combined, f, indent=2, sort_keys=True)

    print(f"Data saved to {output_file}")
    print(f"Total records: {len(combined)}")


if __name__ == "__main__":
    main()
