#!/usr/bin/env python3
"""
azure_openai_full_availability_matrix.py

Scrapes *all* Azure Foundry / Azure OpenAI model availability tables
(Global Standard, Data Zone Standard, Batch, Provisioned, etc.)
from Microsoft Learn and emits a single unified JSON structure:

[
  {
    "region": "australiaeast",
    "availability_type": "Global Standard",
    "model_name": "gpt-5.1, 2025-11-13",
    "is_available": true
  },
  ...
]

Designed for downstream UI filtering / search.
"""

from __future__ import annotations

import json
import re
import sys
from typing import Dict, List

import requests
from bs4 import BeautifulSoup

SOURCE_URL = (
    "https://learn.microsoft.com/en-us/azure/ai-foundry/"
    "foundry-models/concepts/models-sold-directly-by-azure"
)

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}


def fetch_page() -> BeautifulSoup:
    resp = requests.get(SOURCE_URL, headers=HEADERS, timeout=60)
    resp.raise_for_status()
    resp.encoding = 'utf-8'  # Explicitly set encoding to handle emoji/unicode
    return BeautifulSoup(resp.text, "html.parser")


def is_available(cell_text: str) -> bool:
    # Check for checkmark emoji (✅) or its mangled encoding
    return "✅" in cell_text or "\x9c" in cell_text or "✔" in cell_text


def normalize_availability_type(title: str) -> str:
    """
    Turn:
      'Global Standard model availability'
    into:
      'Global Standard'
    """
    return re.sub(
        r"\s+model availability\s*$",
        "",
        title.strip(),
        flags=re.IGNORECASE,
    )


def extract_tables(soup: BeautifulSoup) -> List[Dict]:
    results: List[Dict] = []

    # Find all headings that end in "model availability"
    for heading in soup.find_all(re.compile(r"^h[1-6]$")):
        heading_text = heading.get_text(" ", strip=True)

        if not heading_text.lower().endswith("model availability"):
            continue

        availability_type = normalize_availability_type(heading_text)

        table = heading.find_next("table")
        if not table:
            continue

        # Extract headers
        header_cells = table.find("thead").find_all("th")
        headers = [h.get_text(" ", strip=True) for h in header_cells]

        if len(headers) < 2:
            continue

        region_header = headers[0]
        model_headers = headers[1:]

        # Extract rows
        for row in table.find("tbody").find_all("tr"):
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


def main() -> None:
    soup = fetch_page()
    data = extract_tables(soup)

    # Save to JSON file
    output_file = "model-availability.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, sort_keys=True)
    
    print(f"Data saved to {output_file}")
    print(f"Total records: {len(data)}")


if __name__ == "__main__":
    main()
