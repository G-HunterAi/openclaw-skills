# CSS Selectors and XPath Reference

Complete guide to selecting elements for web scraping.

## CSS Selectors

### Basic Selectors

| Selector | Meaning | Example |
|----------|---------|---------|
| `p` | Element type | `p` selects all `<p>` tags |
| `.class` | Class selector | `.product` selects class="product" |
| `#id` | ID selector | `#header` selects id="header" |
| `*` | All elements | `*` selects everything |

### Combinators

| Selector | Meaning | Example |
|----------|---------|---------|
| `div p` | Descendant | `div p` finds all `<p>` inside `<div>` |
| `div > p` | Child | `div > p` finds direct `<p>` children only |
| `h1 + p` | Adjacent | `h1 + p` finds `<p>` immediately after `<h1>` |
| `h1 ~ p` | General sibling | `h1 ~ p` finds all `<p>` after `<h1>` |

### Attribute Selectors

| Selector | Meaning | Example |
|----------|---------|---------|
| `[attr]` | Has attribute | `[href]` selects all with href |
| `[attr="value"]` | Exact match | `[type="email"]` selects email inputs |
| `[attr*="value"]` | Contains | `[class*="btn"]` selects class containing "btn" |
| `[attr^="value"]` | Starts with | `[href^="https"]` selects links to https |
| `[attr$="value"]` | Ends with | `[src$=".png"]` selects PNG images |
| `[attr~="value"]` | Word match | `[class~="active"]` selects class with "active" word |

### Pseudo-classes

| Selector | Meaning | Example |
|----------|---------|---------|
| `:first-child` | First child | `li:first-child` first list item |
| `:last-child` | Last child | `li:last-child` last list item |
| `:nth-child(n)` | Nth child | `tr:nth-child(2)` second table row |
| `:nth-child(odd)` | Odd children | `tr:nth-child(odd)` odd rows |
| `:nth-child(even)` | Even children | `tr:nth-child(even)` even rows |
| `:contains()` | Text content | Not standard in CSS (use XPath) |

## Practical CSS Selector Examples

### Web Scraping Patterns

**Tables:**
```css
table.data tr td           /* All cells in data table */
table tbody tr:nth-child(n) /* Specific row */
td:nth-child(2)            /* Second column */
```

**Lists:**
```css
ul.products li             /* List items */
ul > li > a                /* Links in list items */
li:nth-child(n)            /* Specific item */
```

**Products:**
```css
div.product                /* Product container */
.product h2.name           /* Product name heading */
.product span.price        /* Price element */
.product img[alt=""]       /* Images without alt text */
```

**Articles:**
```css
article h1                 /* Article title */
article .author            /* Author section */
article .date              /* Publication date */
article .content           /* Main content */
article p                  /* Paragraphs */
```

**Navigation:**
```css
nav a                      /* Navigation links */
a[href*="/category/"]      /* Category links */
a[href^="/products"]       /* Product page links */
a[href$=".pdf"]            /* PDF links */
```

## XPath Expressions

XPath provides more powerful selection than CSS.

### XPath Syntax

| Expression | Meaning | Example |
|------------|---------|---------|
| `/` | Root or next level | `/html/body` absolute path |
| `//` | Any level | `//table` finds table anywhere |
| `.` | Current element | `.//td` finds td in current context |
| `..` | Parent element | `//td/..` finds tr (parent of td) |
| `@` | Attribute | `@href`, `@class`, `@id` |
| `[n]` | Index | `//tr[2]` second row |
| `[last()]` | Last element | `//tr[last()]` last row |

### Predicates

| Expression | Meaning | Example |
|------------|---------|---------|
| `[@attr]` | Has attribute | `//a[@href]` links with href |
| `[@attr="value"]` | Exact match | `//a[@class="active"]` active links |
| `[contains(@attr, "text")]` | Contains | `//a[contains(@href, "products")]` |
| `[starts-with(@attr, "text")]` | Starts with | `//img[starts-with(@src, "https")]` |
| `[text()="value"]` | Text content | `//h1[text()="Products"]` |
| `[contains(text(), "value")]` | Contains text | `//button[contains(text(), "Click")]` |
| `[position()=n]` | Position | `//tr[position()=3]` third row |

### Axis

| Axis | Meaning | Example |
|------|---------|---------|
| `ancestor::` | Parent elements | `//td/ancestor::tr` |
| `child::` | Direct children | `//div/child::p` |
| `descendant::` | Any descendants | `//div/descendant::a` |
| `parent::` | Parent element | `//td/parent::tr` |
| `following::` | Elements after | `//h1/following::p` |
| `preceding::` | Elements before | `//h1/preceding::p` |
| `following-sibling::` | Next siblings | `//h1/following-sibling::p` |
| `preceding-sibling::` | Previous siblings | `//h1/preceding-sibling::h2` |

## Practical XPath Examples

### Complex Selection

**Find by text:**
```xpath
//button[contains(text(), "Add to Cart")]
//h2[text()="Product Name"]
//span[starts-with(text(), "Price:")]
```

**Conditional selection:**
```xpath
//tr[td[contains(@class, "discount")]]  /* Row with discount column */
//div[@class="product"][contains(., "In Stock")]
//a[@href and @title]                   /* Links with href and title */
```

**Multi-level navigation:**
```xpath
//div[@class="container"]//table//tr[position()>1]/td[2]
/* Second column of all rows after header */

//article/div[@class="content"]/p[not(contains(text(), "advertisement"))]
/* Paragraphs that don't contain "advertisement" */
```

**Dynamic content:**
```xpath
//*[self::div or self::section][@data-type="product"]
/* Divs or sections with data-type="product" */

//a[not(starts-with(@href, "#"))]
/* Links that aren't anchor links */
```

## BeautifulSoup Selector Examples

```python
from bs4 import BeautifulSoup
import requests

html = requests.get("https://example.com").text
soup = BeautifulSoup(html, 'html.parser')

# CSS selectors
table = soup.select('table.data')[0]
rows = soup.select('tr')
cells = soup.select('td[data-type="price"]')

# Find methods
div = soup.find('div', class_='product')
divs = soup.find_all('div', class_='product')
link = soup.find('a', href=True)

# Text content
title = soup.find('h1').get_text()
price = soup.find('span', class_='price').get_text().strip()

# Attributes
url = soup.find('a')['href']
alt = soup.find('img')['alt']
```

## Testing Your Selectors

### In Browser Console
```javascript
// Test CSS selector
document.querySelectorAll('table.data tr')

// Test with jQuery
$('table.data tr')
```

### With Python
```python
from bs4 import BeautifulSoup

html = "<html>...</html>"
soup = BeautifulSoup(html, 'html.parser')

# Test CSS selector
results = soup.select('your.selector.here')
print(len(results), "elements found")
for result in results:
    print(result.get_text())
```

## Common Patterns

### Get all table rows and columns:
```python
table = soup.find('table')
for row in table.find_all('tr')[1:]:  # Skip header
    cells = row.find_all('td')
    data = [cell.get_text().strip() for cell in cells]
```

### Extract links:
```python
links = []
for a in soup.find_all('a', href=True):
    links.append({
        'text': a.get_text(),
        'url': a['href']
    })
```

### Get nested elements:
```python
products = soup.select('div.product')
for product in products:
    name = product.select_one('.name').get_text()
    price = product.select_one('.price').get_text()
    image = product.select_one('img')['src']
```

## Debugging Tips

1. **Inspect element in browser** — Right-click → Inspect
2. **Copy selector from DevTools** — Right-click → Copy Selector
3. **Test in console** — Use `document.querySelectorAll()` first
4. **Check element hierarchy** — Understand parent-child structure
5. **Look for unique identifiers** — ID or distinctive classes
6. **Handle dynamic content** — May require waiting for JavaScript
