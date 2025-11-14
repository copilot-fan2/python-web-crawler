# main.py

from crawler.crawler import Crawler
from spiders.example_spider import ExampleSpider

def main():
    crawler = Crawler()
    example_spider = ExampleSpider()
    
    crawler.add_spider(example_spider)
    crawler.start_crawl()

if __name__ == "__main__":
    main()