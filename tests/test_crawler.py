import unittest
from src.crawler.crawler import Crawler
from src.spiders.example_spider import ExampleSpider

class TestCrawler(unittest.TestCase):

    def setUp(self):
        self.crawler = Crawler()
        self.spider = ExampleSpider()

    def test_add_spider(self):
        self.crawler.add_spider(self.spider)
        self.assertIn(self.spider, self.crawler.spiders)

    def test_start_crawl(self):
        self.crawler.add_spider(self.spider)
        result = self.crawler.start_crawl()
        self.assertTrue(result)

if __name__ == '__main__':
    unittest.main()