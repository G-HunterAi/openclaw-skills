---
name: web-scraper
version: 1.0.0
description: >
  Extract structured data from any web page. Parse HTML, extract tables, handle pagination, and output clean JSON, CSV, or Markdown. Use this skill when the user wants to: scrape a website, extract data from a URL, pull tables from web pages, collect data from multiple pages, or says "get data from this site", "extract the table", "scrape these results." Also trigger for "scrape", "extract", "web data", "parse HTML", or "crawl."
author: G-HunterAi
license: MIT
tags: [scraping, web, data-extraction, html, parsing]
platforms: [all]
category: research
metadata:
  clawdbot:
    emoji: "🕷️"
    requires:
      bins: [python3, curl]
---

# web-scraper

Extract structured data from any web page. Handles HTML parsing, table extraction, pagination, and clean output to JSON, CSV, or Markdown.

## When to Use

**Perfect for:**
- Extracting tables from web pages
- Scraping article text and metadata
- Collecting data from paginated results
- Pulling product information from listings
- Gathering research data from multiple pages
- Converting web content to structured formats

**Not ideal for:**
- Browser interaction or form filling (use browser-automation)
- API consumption (just call the API directly)
- Real-time monitoring (use scheduled tasks)
- JavaScript-heavy sites (use browser tools)
- Login-protected content (requires authentication)

## Prerequisites

- Python 3.10+
- Libraries: `requests`, `beautifulsoup4`
- Install: `pip install requests beautifulsoup4`
- Basic understanding of CSS selectors or XPath

## Quick Start

### Extract a Table in 3 Steps

**Step 1:** Identify the target URL
```
https://example.com/data-table
```

**Step 2:** Write a scraper
```python
from web_scraper import scrape_table

table_data = scrape_table(
    url="https://example.com/data-table",
    selector="table.data-table"
)
```

**Step 3:** Export the data
```python
table_data.to_csv("output.csv")
# Or: table_data.to_json("output.json")
```

## Core Examples

### Example 1: Extract Single Table
```python
from web_scraper import scrape_table

result = scrape_table(
    url="https://en.wikipedia.org/wiki/List_of_countries_by_population",
    selector="table.sortable",
    output_format="csv"
)
print(result)
```

### Example 2: Scrape Article Text
```python
from web_scraper import scrape_article

article = scrape_article(
    url="https://example.com/blog/article",
    selectors={
        "title": "h1.title",
        "author": "span.author",
        "date": "time.published",
        "content": "article.body"
    }
)
```

### Example 3: Paginated Results
```python
from web_scraper import scrape_paginated

results = scrape_paginated(
    base_url="https://example.com/products",
    selector="div.product",
    page_param="page",
    pages=5,  # Scrape 5 pages
    extract_fields={
        "name": "h2.product-name",
        "price": "span.price",
        "rating": "span.rating"
    }
)

results.to_csv("products.csv")
```

### Example 4: Multiple Pages Collection
```python
from web_scraper import scrape_multiple

urls = [
    "https://site.com/page1",
    "https://site.com/page2",
    "https://site.com/page3"
]

all_data = scrape_multiple(
    urls=urls,
    selector="table.data",
    combine=True
)
```

### Example 5: Export to Multiple Formats
```python
from web_scraper import scrape_table

table = scrape_table(
    url="https://example.com/data",
    selector="table"
)

# Export as CSV
table.to_csv("data.csv")

# Export as JSON
table.to_json("data.json")

# Export as Markdown
table.to_markdown("data.md")
```

## Ethics & Compliance

### Respect robots.txt

Before scraping, check site's scraping policy:

```python
from web_scraper import check_robots

allowed = check_robots("https://example.com/robots.txt")
if not allowed:
    print("Site requests no scraping")
```

### Rate Limiting

Respect servers with delays:

```python
from web_scraper import scrape_paginated
import time

results = scrape_paginated(
    base_url="https://example.com/products",
    selector="div.product",
    delay_between_requests=2  # 2 second delay
)
```

### Best Practices

1. **Always check Terms of Service** — Verify scraping is allowed
2. **Don't overload servers** — Use reasonable delays (1-2 seconds)
3. **Identify yourself** — Use appropriate user agents
4. **Respect robots.txt** — Honor disallow rules
5. **Don't scrape login-protected content** — Requires explicit permission
6. **Cache results** — Don't re-scrape unchanged data
7. **Attribute sources** — Credit original website

## Works Well With

- **in-depth-research** — Scrape sources for research
- **data-analysis** — Scrape data tables for analysis
- **news-aggregator-skill** — Additional news sources
- **browser-automation** — For JS-heavy sites that need a real browser

## Error Handling

### 403 Forbidden
```
Error: "Access Denied (403)"
→ Cause: Site blocks automated access
→ Solution: Add headers, reduce request rate, or get permission
```

### Timeout
```
Error: "Request timed out after 30 seconds"
→ Cause: Page takes too long to load
→ Solution: Increase timeout, check connection, try different time
```

### Malformed HTML
```
Error: "HTML parsing failed"
→ Cause: Page structure is unusual or dynamic
→ Solution: Use browser tools for JavaScript sites
```

### Rate Limited
```
Error: "429 Too Many Requests"
→ Cause: Too many requests too quickly
→ Solution: Add delays (2+ seconds), space out requests over time
```

### robots.txt Blocked
```
Warning: "This path disallows scraping"
→ Solution: Check robots.txt, consider alternatives, ask permission
```

## Verification

After scraping:

1. **Check row count** — Expected number of records?
2. **Spot-check values** — Compare with source page
3. **Verify field extraction** — Correct columns extracted?
4. **Data types correct** — Numbers not strings?
5. **No duplicates** — Pagination handled correctly?

## Additional Resources

See the `references/` directory for:
- `selectors.md` — CSS selector and XPath patterns
- `pagination.md` — Multi-page scraping strategies
- `ethics.md` — Legal and ethical considerations

See `scripts/` for:
- `scrape.py` — Complete Python utility with all functions
