# Azure OpenAI Model Availability Explorer

Interactive web application for exploring Azure OpenAI model availability across regions and deployment types.

## Features

- **Interactive Filtering**: Filter by region, model name, and availability status
- **Wildcard Search**: Use `*` for pattern matching (e.g., `gpt-4*`, `*turbo`, `*us*`)
- **Visual Deployment Types**: Click histogram bars to filter by deployment type
- **Autocomplete**: Smart suggestions for regions and model names
- **Light/Dark Mode**: Toggle between themes with persistent preference
- **Deployment Definitions**: Learn about different deployment types
- **Real-time Stats**: View filtered counts and availability percentages

## Usage

Simply open `index.html` in a browser, or visit the [live demo](https://donal.phipps.github.io/openai-model-listings/).

### Filter Examples

- Region: `east`, `*us*`, `west*2`
- Model: `gpt-4*`, `*turbo`, `gpt-3.5`
- Click histogram bars to toggle deployment types
- Use "Available only" toggle to show only available models

## Data

The model availability data is scraped from two official Microsoft Learn pages
and merged into a single JSON file using `scrape-2.py`:

1. **Azure OpenAI models** — [Region availability for Foundry Models sold by Azure](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
   (transposed layout: rows are model/version, columns are regions).
2. **Partner Foundry Models** (BFL / Cohere / DeepSeek / Meta / Microsoft /
   Mistral / Moonshot AI / xAI) — [Foundry Models sold by Azure](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-models/concepts/models-sold-directly-by-azure)
   (rows are regions, columns are models).

To update the data:

```bash
python3 scrape-2.py
```

This regenerates `model-availability.json` with the latest availability information
across all deployment types (Global Standard, Global Batch, Global Provisioned
managed, Data Zone Standard, Data Zone Batch, Data Zone Provisioned managed,
Standard, Provisioned managed).

## Files

- `index.html` - Main application interface
- `model-availability.json` - Scraped model availability data
- `deployment-definitions.json` - Deployment type definitions
- `scrape-2.py` - Data scraper script
- `context.md` - Development notes

## Technology

- Vanilla HTML/CSS/JavaScript (no frameworks)
- Inter font from Google Fonts
- Font Awesome icons
- Design tokens with CSS custom properties
- localStorage for theme persistence
