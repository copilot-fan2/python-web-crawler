class ExampleSpider:
    def __init__(self, name):
        self.name = name

    def start_requests(self):
        # This method should initiate requests to the target URLs
        pass

    def parse(self, response):
        # This method should extract data from the fetched content
        pass