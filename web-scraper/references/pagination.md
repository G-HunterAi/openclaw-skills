# Pagination Patterns

Strategies for scraping multi-page websites.

## Common Pagination Types

### 1. Query Parameter Pagination

**Pattern:** URL changes with page number parameter

```
https://example.com/products?page=1
https://example.com/products?page=2
https://example.com/products?p=3
https://example.com/products?offset=0&limit=20
```

**Implementation:**
```python
from web_scraper import scrape_paginated

results = scrape_paginated(
    base_url="https://example.com/products",
    page_param="page",
    pages=5,
    selector="div.product"
)
```

### 2. Path-based Pagination

**Pattern:** URL path changes

```
https://example.com/products/page/1
https://example.com/products/page/2
https://example.com/page-1/data
https://example.com/results-2
```

**Implementation:**
```python
from web_scraper import scrape_multiple

urls = [
    f"https://example.com/products/page/{i}"
    for i in range(1, 6)
]

results = scrape_multiple(
    urls=urls,
    selector="div.product",
    combine=True
)
```

### 3. Offset/Limit Pagination

**Pattern:** Offset and limit parameters

```
https://example.com/api/data?offset=0&limit=20
https://example.com/api/data?offset=20&limit=20
https://example.com/api/data?offset=40&limit=20
```

**Implementation:**
```python
urls = []
for offset in range(0, 100, 20):  # 5 pages of 20 items
    url = f"https://example.com/api/data?offset={offset}&limit=20"
    urls.append(url)

results = scrape_multiple(urls=urls, selector="item")
```

### 4. Infinite Scroll Pagination

**Pattern:** JavaScript loads more content (requires browser)

```javascript
// Not suitable for simple requests, use browser-automation skill
```

## Scraping Multiple Pages

### Sequential Scraping with Delays

```python
import time
from web_scraper import scrape_table
import pandas as pd

all_data = []

for page in range(1, 6):
    url = f"https://example.com/products?page={page}"

    table = scrape_table(
        url=url,
        selector="table.results"
    )

    all_data.append(table)

    # Delay to respect server
    time.sleep(2)

# Combine all pages
combined = pd.concat(all_data, ignore_index=True)
combined.to_csv("all_products.csv", index=False)
```

### Detect Last Page Automatically

```python
import requests
from bs4 import BeautifulSoup

def has_next_page(url, next_selector="a.next:not(.disabled)"):
    """Check if there's a next page link"""
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'html.parser')

    next_link = soup.select_one(next_selector)
    return next_link is not None

def get_next_url(url, next_selector="a.next"):
    """Get the URL of the next page"""
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'html.parser')

    next_link = soup.select_one(next_selector)
    if next_link and next_link.get('href'):
        return next_link['href']
    return None

# Usage
url = "https://example.com/products?page=1"
all_data = []

while url:
    table = scrape_table(url=url, selector="table")
    all_data.append(table)

    url = get_next_url(url)
    if url:
        time.sleep(2)  # Respect server
```

### Loop Until No New Data

```python
import pandas as pd
import time

all_data = []
page = 1
last_count = None

while True:
    url = f"https://example.com/products?page={page}"

    try:
        table = scrape_table(url=url, selector="table.products")

        # Check if we got data
        current_count = len(table)
        if current_count == 0:
            break  # Empty page, we're done

        if last_count is not None and current_count == last_count:
            break  # Same data, likely duplicate

        all_data.append(table)
        last_count = current_count
        page += 1
        time.sleep(2)

    except Exception as e:
        print(f"Error on page {page}: {e}")
        break

combined = pd.concat(all_data, ignore_index=True)
```

## Handling Different Page Patterns

### Pattern: page=0 vs page=1

Some sites start at 0, others at 1. Test first:

```python
def find_starting_page(base_url):
    """Determine if pagination starts at 0 or 1"""

    for start_page in [0, 1]:
        url = f"{base_url}?page={start_page}"
        response = requests.get(url)

        if response.status_code == 200:
            soup = BeautifulSoup(response.content, 'html.parser')
            content = soup.select(selector)

            if len(content) > 0:
                return start_page

    return 1  # Default

start = find_starting_page("https://example.com/products")
```

### Pattern: URL fragments (#)

Some sites use hash-based routing (requires browser):

```
https://example.com/products#page=1
https://example.com/products#page=2
```

These require JavaScript to load. Use browser-automation skill instead.

## Scraping Product Listings

Common structure for e-commerce sites:

```python
from web_scraper import scrape_paginated
import pandas as pd

def scrape_products(base_url, pages=10):
    """Scrape product listings with pagination"""

    results = scrape_paginated(
        base_url=base_url,
        page_param="page",
        pages=pages,
        selector="div.product-card",
        extract_fields={
            "name": "h2.product-name",
            "price": "span.price",
            "rating": "span.rating",
            "url": "a.product-link",
            "image": "img.product-image"
        },
        delay_between_requests=2
    )

    # Clean data
    df = pd.DataFrame(results)
    df['price'] = df['price'].str.replace('$', '').astype(float)
    df['rating'] = df['rating'].astype(float)

    return df

products = scrape_products("https://shop.example.com/products")
products.to_csv("products.csv", index=False)
```

## Common Pagination Issues

### Issue: Duplicate Content

**Problem:** Pages show same products repeatedly

**Solution:** Track by unique identifier:

```python
seen_ids = set()
unique_data = []

for page in range(1, pages+1):
    data = scrape_page(page)

    for item in data:
        item_id = item.get('id')
        if item_id not in seen_ids:
            seen_ids.add(item_id)
            unique_data.append(item)
```

### Issue: Rate Limited

**Problem:** Server blocks rapid requests

**Solution:** Increase delays and use backoff:

```python
import time
import random

def scrape_with_backoff(url, max_retries=3):
    for attempt in range(max_retries):
        try:
            response = requests.get(url, timeout=10)

            if response.status_code == 429:
                # Rate limited, wait longer
                wait_time = (2 ** attempt) + random.random()
                print(f"Rate limited, waiting {wait_time:.1f}s")
                time.sleep(wait_time)
                continue

            response.raise_for_status()
            return response

        except requests.exceptions.RequestException as e:
            if attempt < max_retries - 1:
                time.sleep(2 ** attempt)
            else:
                raise
```

### Issue: Dynamic Page Loading

**Problem:** Content loads with JavaScript

**Solution:** Not suitable for requests library, use browser-automation

## Performance Optimization

### Parallel Scraping (Advanced)

```python
from concurrent.futures import ThreadPoolExecutor, as_completed
import time

def scrape_page(page):
    url = f"https://example.com/products?page={page}"
    return scrape_table(url=url, selector="table")

# Scrape 5 pages in parallel
with ThreadPoolExecutor(max_workers=3) as executor:
    futures = [executor.submit(scrape_page, p) for p in range(1, 6)]

    all_data = []
    for future in as_completed(futures):
        try:
            data = future.result()
            all_data.append(data)
        except Exception as e:
            print(f"Error: {e}")
```

**Note:** Use parallelism responsibly. Always respect robots.txt and rate limits.

## Best Practices

1. **Add delays between requests** — Minimum 1-2 seconds
2. **Implement error handling** — Network issues happen
3. **Detect page end** — Don't scrape forever
4. **Check for duplicates** — Avoid counting same data twice
5. **Monitor data quality** — Spot-check each page
6. **Respect robots.txt** — Check if pagination is allowed
7. **Cache results** — Don't re-scrape unchanged pages
8. **Log progress** — Know where you are in scraping
