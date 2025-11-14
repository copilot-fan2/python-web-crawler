import unittest
from src.parsers.html_parser import HTMLParser

class TestHTMLParser(unittest.TestCase):

    def setUp(self):
        self.parser = HTMLParser()

    def test_parse_html(self):
        html_content = "<html><body><h1>Test</h1></body></html>"
        expected_output = {"h1": "Test"}
        result = self.parser.parse_html(html_content)
        self.assertEqual(result, expected_output)

    def test_parse_empty_html(self):
        html_content = ""
        expected_output = {}
        result = self.parser.parse_html(html_content)
        self.assertEqual(result, expected_output)

if __name__ == '__main__':
    unittest.main()