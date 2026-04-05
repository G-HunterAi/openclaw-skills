# web-scraper Skill

Extract structured data from web pages. Parse HTML, extract tables, handle pagination, output JSON/CSV/Markdown.

## Quick Links

- **SKILL.md** — Full documentation and usage guide
- **references/selectors.md** — CSS selector and XPath patterns
- **references/pagination.md** — Multi-page scraping patterns
- **references/ethics.md** — Legal and ethical considerations
- **scripts/scrape.py** — Python utility with all functions

## Installation

```bash
pip install requests beautifulsoup4
```

## Setup

1. Python 3.10+ required
2. Install dependencies
3. Use in your scripts or as a skill

## Basic Usage

```python
from web_scraper import scrape_table

table = scrape_table(
    url="https://example.com/data",
    selector="table.results"
)

table.to_csv("output.csv")
```

## Common Tasks

### Extract a table
```python
scrape_table(url="...", selector="table")
```

### Scrape article content
```python
scrape_article(url="...", selectors={...})
```

### Handle pagination
```python
scrape_paginated(base_url="...", pages=5)
```

### Multiple pages
```python
scrape_multiple(urls=[...])
```

## Ethics

- Always check robots.txt
- Respect rate limits (2+ second delays)
- Don't scrape login-protected content
- Verify Terms of Service allow scraping
- Attribute sources

## Support

- Check SKILL.md for detailed examples
- Review references/ for patterns and ethics
- See scripts/scrape.py for implementation details
