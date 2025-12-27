import scrapy
import json


class WesaProductLinesSpider(scrapy.Spider):
    name = 'wesa'
    start_urls = ['https://wesatradeshow.com/january-2026/product-lines/']
    
    custom_settings = {
        'USER_AGENT': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'ROBOTSTXT_OBEY': True,
        'CONCURRENT_REQUESTS': 1,
        'DOWNLOAD_DELAY': 1,
    }
    
    def parse(self, response):
        # Get all column divs
        columns = response.css('div.col-12.col-sm-6.col-md-3')
        
        products = []
        
        for col in columns:
            # Get the paragraph element
            p_elem = col.css('p')
            
            if p_elem:
                # Check if paragraph contains a link
                link = p_elem.css('a')
                
                if link:
                    # Entry has a URL
                    name = link.css('a::text').get()
                    url = link.css('a::attr(href)').get()
                    
                    if name:
                        name = name.strip()
                        url = url.strip() if url else None
                        
                        product = {
                            'name': name,
                            'url': url
                        }
                        products.append(product)
                        yield product
                        
                        self.logger.info(f"Found (with URL): {name} - {url}")
                else:
                    # Entry has no link - just a name
                    name = p_elem.css('p::text').get()
                    
                    if name:
                        name = name.strip()
                        
                        product = {
                            'name': name,
                            'url': None
                        }
                        products.append(product)
                        yield product
                        
                        self.logger.info(f"Found (no URL): {name}")
        
        # Save all products to a JSON file
        self.save_to_json(products)
        self.logger.info(f"Total products scraped: {len(products)}")
    
    def save_to_json(self, products):
        """Save scraped data to JSON file"""
        with open('wesa_product_lines.json', 'w', encoding='utf-8') as f:
            json.dump(products, f, indent=2, ensure_ascii=False)
        
        self.logger.info(f"Saved {len(products)} products to wesa_product_lines.json")


# To run this spider:
# 
# Method 1 - Direct run (save as wesa_spider.py):
# scrapy runspider wesa_spider.py -o output.json
# 
# Method 2 - Create a Scrapy project:
# scrapy startproject wesa_scraper
# cd wesa_scraper
# # Copy this file to wesa_scraper/spiders/wesa_spider.py
# scrapy crawl wesa_product_lines -o output.json
#
# Method 3 - Save to CSV instead:
# scrapy runspider wesa_spider.py -o output.csv