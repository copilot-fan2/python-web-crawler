# Configuration settings for the web crawler

USER_AGENT = "MyWebCrawler/1.0"
TIMEOUT = 10  # seconds
MAX_RETRIES = 3
DELAY_BETWEEN_REQUESTS = 1  # seconds
OUTPUT_FORMAT = "json"  # options: json, csv
STORAGE_PATH = "data/crawled_data.json"  # path to store crawled data