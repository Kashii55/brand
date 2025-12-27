# WESA Product Lines Scraper

This Scrapy spider extracts product line names and their associated URLs from the **WESA Trade Show – January 2026 Product Lines** page.

**Target URL:**  
WESA Trade Show Product Lines (January 2026)

---

## Features

- Scrapes all product line names listed on the page  
- Captures product URLs when available  
- Handles entries with and without links  
- Exports data to JSON or CSV  
- Uses polite crawling settings (delay + robots.txt)

---

## Requirements

- Python 3.8+
- Scrapy

Install Scrapy if not already installed:

```bash
pip install scrapy
```

---

## Spider Details

- **Spider Name:** `wesa`
- **Start URL:**  
  `https://wesatradeshow.com/january-2026/product-lines/`
- **Output Fields:**
  - `name` – Product line name  
  - `url` – Product website URL (nullable)

---

## How It Works

The spider:
1. Selects all product columns using CSS selectors
2. Extracts product names
3. Detects whether a product has a hyperlink
4. Saves all results to a JSON file (`wesa_product_lines.json`)
5. Optionally exports via Scrapy feed exports

---

## Run Instructions

### Method 1: Run Spider Directly

```bash
scrapy runspider wesa_spider.py -o output.json
```

### Method 2: Inside a Scrapy Project

```bash
scrapy startproject wesa_scraper
cd wesa_scraper
```

Copy the spider file into:

```
wesa_scraper/spiders/wesa_spider.py
```

Then run:

```bash
scrapy crawl wesa -o output.json
```

---

## Export Formats

### JSON (default)

```bash
scrapy runspider wesa_spider.py -o output.json
```

### CSV

```bash
scrapy runspider wesa_spider.py -o output.csv
```

---

## Output Example

```json
{
  "name": "Sample Product Line",
  "url": "https://example.com"
}
```

---

## Notes

- Respects `robots.txt`
- Uses a single concurrent request to avoid server overload
- Includes a 1-second download delay

---
