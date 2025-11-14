class Fetcher:
    def fetch_page(self, url):
        import requests
        try:
            response = requests.get(url)
            response.raise_for_status()
            return response.text
        except requests.RequestException as e:
            print(f"Error fetching {url}: {e}")
            return None

    def handle_response(self, content):
        # Process the fetched content (to be implemented)
        pass