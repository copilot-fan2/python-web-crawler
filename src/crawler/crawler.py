class Crawler:
    def __init__(self):
        self.spiders = []

    def add_spider(self, spider):
        self.spiders.append(spider)

    def start_crawl(self):
        for spider in self.spiders:
            spider.start_requests()