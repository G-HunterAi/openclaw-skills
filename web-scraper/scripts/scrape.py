#!/usr/bin/env python3
"""
web-scraper utility script
Extract structured data from web pages using requests and BeautifulSoup.

Usage:
    python scrape.py <url> <selector> [--output format] [--pages n]
    python -c "from scrape import scrape_table; scrape_table('url', 'selector')"
"""

import requests
import time
import csv
import json
from typing import List, Dict, Optional, Union
from urllib.parse import urlparse, urljoin
from pathlib import Path
from bs4 import BeautifulSoup
import pandas as pd


# Configuration
DEFAULT_USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
)
DEFAULT_TIMEOUT = 30
DEFAULT_DELAY = 2.0


class WebScraper:
    """Main scraper class for web data extraction."""

    def __init__(self, user_agent=DEFAULT_USER_AGENT, timeout=DEFAULT_TIMEOUT):
        self.user_agent = user_agent
        self.timeout = timeout
        self.headers = {"User-Agent": user_agent}

    def fetch_page(self, url: str) -> Optional[BeautifulSoup]:
        """Fetch and parse a web page."""
        try:
            response = requests.get(url, headers=self.headers, timeout=self.timeout)
            response.raise_for_status()
            return BeautifulSoup(response.content, 'html.parser')

        except requests.exceptions.MissingSchema:
            print(f"Error: Invalid URL: {url}")
            return None
        except requests.exceptions.ConnectionError:
            print(f"Error: Could not connect to {url}")
            return None
        except requests.exceptions.Timeout:
            print(f"Error: Request timed out for {url}")
            return None
        except requests.exceptions.HTTPError as e:
            print(f"Error: HTTP {response.status_code} for {url}")
            return None

    def scrape_table(self, url: str, selector: str = "table") -> Optional[pd.DataFrame]:
        """
        Extract a table from a web page.

        Args:
            url: Target URL
            selector: CSS selector for the table

        Returns:
            DataFrame with table data
        """
        soup = self.fetch_page(url)
        if not soup:
            return None

        try:
            tables = soup.select(selector)
            if not tables:
                print(f"No tables found with selector: {selector}")
                return None

            table = tables[0]
            rows = []

            # Extract headers
            headers = []
            header_row = table.find('thead')
            if header_row:
                headers = [th.get_text().strip() for th in header_row.find_all(['th', 'td'])]
            else:
                # Use first row as headers
                first_row = table.find('tr')
                headers = [td.get_text().strip() for td in first_row.find_all(['th', 'td'])]

            # Extract data rows
            tbody = table.find('tbody') or table
            for row in tbody.find_all('tr')[1 if header_row else 1:]:
                cells = [td.get_text().strip() for td in row.find_all(['td', 'th'])]
                if cells:
                    rows.append(cells)

            # Create DataFrame
            df = pd.DataFrame(rows, columns=headers)
            return df

        except Exception as e:
            print(f"Error extracting table: {e}")
            return None

    def scrape_article(self, url: str, selectors: Dict[str, str]) -> Optional[Dict]:
        """
        Extract article content using CSS selectors.

        Args:
            url: Target URL
            selectors: Dict of field names to CSS selectors

        Returns:
            Dict with extracted fields
        """
        soup = self.fetch_page(url)
        if not soup:
            return None

        result = {}
        for field, selector in selectors.items():
            element = soup.select_one(selector)
            result[field] = element.get_text().strip() if element else None

        return result

    def scrape_elements(self, url: str, selector: str,
                       fields: Optional[Dict[str, str]] = None) -> Optional[List[Dict]]:
        """
        Extract multiple elements with specified fields.

        Args:
            url: Target URL
            selector: CSS selector for container elements
            fields: Dict of field names to CSS selectors within container

        Returns:
            List of dicts with extracted data
        """
        soup = self.fetch_page(url)
        if not soup:
            return None

        elements = soup.select(selector)
        if not elements:
            print(f"No elements found with selector: {selector}")
            return None

        results = []
        for element in elements:
            if fields:
                record = {}
                for field, field_selector in fields.items():
                    sub_element = element.select_one(field_selector)
                    record[field] = sub_element.get_text().strip() if sub_element else None
                results.append(record)
            else:
                results.append({"text": element.get_text().strip()})

        return results

    def scrape_paginated(self, base_url: str, selector: str,
                         fields: Optional[Dict[str, str]] = None,
                         page_param: str = "page",
                         pages: int = 5,
                         delay: float = DEFAULT_DELAY) -> Optional[List[Dict]]:
        """
        Scrape multiple pages with pagination.

        Args:
            base_url: Base URL without pagination
            selector: CSS selector for items
            fields: Fields to extract from each item
            page_param: Name of page parameter
            pages: Number of pages to scrape
            delay: Delay between requests (seconds)

        Returns:
            Combined list of all extracted data
        """
        all_data = []

        for page in range(1, pages + 1):
            # Build URL
            separator = "&" if "?" in base_url else "?"
            url = f"{base_url}{separator}{page_param}={page}"

            print(f"Scraping page {page}...")
            data = self.scrape_elements(url, selector, fields)

            if data:
                all_data.extend(data)
            else:
                print(f"No data on page {page}, stopping")
                break

            # Respect server
            if page < pages:
                time.sleep(delay)

        return all_data if all_data else None

    def scrape_multiple_urls(self, urls: List[str], selector: str,
                            fields: Optional[Dict[str, str]] = None,
                            delay: float = DEFAULT_DELAY) -> Optional[List[Dict]]:
        """
        Scrape multiple URLs and combine results.

        Args:
            urls: List of URLs to scrape
            selector: CSS selector for items
            fields: Fields to extract
            delay: Delay between requests

        Returns:
            Combined results from all URLs
        """
        all_data = []

        for i, url in enumerate(urls):
            print(f"Scraping {i+1}/{len(urls)}: {url}")
            data = self.scrape_elements(url, selector, fields)

            if data:
                all_data.extend(data)

            if i < len(urls) - 1:
                time.sleep(delay)

        return all_data if all_data else None

    def check_robots_txt(self, url: str, path: str = "/") -> bool:
        """
        Check if path is allowed in robots.txt.

        Args:
            url: Base URL
            path: Path to check

        Returns:
            True if allowed, False if disallowed
        """
        try:
            parsed = urlparse(url)
            robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"

            response = requests.get(robots_url, timeout=self.timeout)
            if response.status_code != 200:
                return True  # No robots.txt, assume allowed

            robots_content = response.text
            lines = robots_content.lower().split('\n')

            # Simple check for User-agent: * and Disallow
            in_user_agent = False
            for line in lines:
                if 'user-agent: *' in line.lower():
                    in_user_agent = True
                elif line.startswith('user-agent:'):
                    in_user_agent = False
                elif in_user_agent and 'disallow:' in line.lower():
                    disallow_path = line.split(':', 1)[1].strip().lower()
                    if path.lower().startswith(disallow_path):
                        return False

            return True

        except Exception as e:
            print(f"Could not check robots.txt: {e}")
            return True  # Assume allowed on error


# Convenience functions
def scrape_table(url: str, selector: str = "table") -> Optional[pd.DataFrame]:
    """Extract table from URL."""
    scraper = WebScraper()
    return scraper.scrape_table(url, selector)


def scrape_article(url: str, selectors: Dict[str, str]) -> Optional[Dict]:
    """Extract article from URL."""
    scraper = WebScraper()
    return scraper.scrape_article(url, selectors)


def scrape_elements(url: str, selector: str,
                   fields: Optional[Dict[str, str]] = None) -> Optional[List[Dict]]:
    """Extract multiple elements from URL."""
    scraper = WebScraper()
    return scraper.scrape_elements(url, selector, fields)


def scrape_paginated(base_url: str, selector: str,
                    fields: Optional[Dict[str, str]] = None,
                    page_param: str = "page",
                    pages: int = 5,
                    delay: float = DEFAULT_DELAY) -> Optional[List[Dict]]:
    """Scrape paginated results."""
    scraper = WebScraper()
    return scraper.scrape_paginated(base_url, selector, fields, page_param, pages, delay)


def scrape_multiple(urls: List[str], selector: str,
                   fields: Optional[Dict[str, str]] = None,
                   delay: float = DEFAULT_DELAY) -> Optional[List[Dict]]:
    """Scrape multiple URLs."""
    scraper = WebScraper()
    return scraper.scrape_multiple_urls(urls, selector, fields, delay)


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 3:
        print("Usage: python scrape.py <url> <selector> [--output csv|json]")
        print("\nExample:")
        print("  python scrape.py https://example.com/data table.results --output csv")
        sys.exit(1)

    url = sys.argv[1]
    selector = sys.argv[2]
    output_format = "csv"

    # Parse options
    if "--output" in sys.argv:
        idx = sys.argv.index("--output")
        if idx + 1 < len(sys.argv):
            output_format = sys.argv[idx + 1]

    # Scrape
    print(f"Scraping {url} with selector '{selector}'...")
    result = scrape_table(url, selector)

    if result is not None:
        print(f"\nExtracted {len(result)} rows, {len(result.columns)} columns")

        # Output
        if output_format == "json":
            print(result.to_json(orient="records", indent=2))
        elif output_format == "csv":
            print(result.to_csv(index=False))
        else:
            print(result.to_string())
    else:
        print("Failed to scrape data")
        sys.exit(1)
