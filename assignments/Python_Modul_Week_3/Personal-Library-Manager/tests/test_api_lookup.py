import unittest
from unittest.mock import patch
import requests
from library_app.api_lookup import lookup_book


class TestLookupBook(unittest.TestCase):

    @patch("library_app.api_lookup.requests.get")
    def test_successful_lookup(self, mock_get):
        mock_get.return_value.json.return_value = {
            "docs": [
                {
                    "title": "Dune",
                    "author_name": ["Frank Herbert"],
                    "first_publish_year": 1965,
                    "subject": ["Science Fiction"]
                }
            ]
        }
        expected = {
            "title": "Dune",
            "author": "Frank Herbert",
            "year": 1965,
            "genre": "Science Fiction"
        }
        result = lookup_book("Dune")
        self.assertEqual(result, expected)


    @patch("library_app.api_lookup.requests.get")
    def test_book_not_found(self, mock_get):
        mock_get.return_value.json.return_value = {
            "docs": []
        }
        result = lookup_book("Nonexistent Book")
        self.assertIsNone(result)

    @patch("library_app.api_lookup.requests.get")
    def test_connection_error(self, mock_get):
        mock_get.side_effect = requests.exceptions.ConnectionError
        result = lookup_book("Dune")
        self.assertIsNone(result)

    @patch("library_app.api_lookup.requests.get")
    def test_timeout_error(self, mock_get):
        mock_get.side_effect = requests.exceptions.Timeout
        result = lookup_book("Dune")
        self.assertIsNone(result)
    
    @patch("library_app.api_lookup.requests.get")
    def test_http_error(self, mock_get):
        mock_get.return_value.raise_for_status.side_effect = requests.exceptions.HTTPError
        result = lookup_book("Dune")
        self.assertIsNone(result)

    @patch("library_app.api_lookup.requests.get")
    def test_missing_author(self, mock_get):
        mock_get.return_value.json.return_value = {
            "docs": [
                {
                    "title": "Dune",
                    "first_publish_year": 1965,
                    "subject": ["Science Fiction"]
                }
            ]
        }
        result = lookup_book("Dune")
        self.assertIsNone(result)

    @patch("library_app.api_lookup.requests.get")
    def test_missing_year(self, mock_get):
        mock_get.return_value.json.return_value = {
            "docs": [
                {
                    "title": "Dune",
                    "author_name": ["Frank Herbert"],
                    "subject": ["Science Fiction"]
                }
            ]
        }
        result = lookup_book("Dune")
        self.assertIsNone(result)
    @patch("library_app.api_lookup.requests.get")
    def test_missing_title(self, mock_get):
        mock_get.return_value.json.return_value = {
            "docs": [
                {
                    "author_name": ["Frank Herbert"],
                    "first_publish_year": 1965,
                    "subject": ["Science Fiction"]
                }
            ]
        }
        result = lookup_book("Dune")
        self.assertIsNone(result)
        
    @patch("library_app.api_lookup.requests.get")
    def test_missing_genre(self, mock_get):
        mock_get.return_value.json.return_value = {
            "docs": [
                {
                    "title": "Dune",
                    "author_name": ["Frank Herbert"],
                    "first_publish_year": 1965
                }
            ]
        }

        result = lookup_book("Dune")

        self.assertEqual(result["genre"], "Unknown")
    @patch("library_app.api_lookup.requests.get")
    def test_multiple_results(self, mock_get):
        mock_get.return_value.json.return_value = {
            "docs": [
                {
                    "title": "Dune",
                    "author_name": ["Frank Herbert"],
                    "first_publish_year": 1965,
                    "subject": ["Science Fiction"]
                },
                {
                    "title": "Dune Messiah",
                    "author_name": ["Frank Herbert"],
                    "first_publish_year": 1969,
                    "subject": ["Science Fiction"]
                }
            ]
        }
        expected = {
            "title": "Dune",
            "author": "Frank Herbert",
            "year": 1965,
            "genre": "Science Fiction"
        }
        result = lookup_book("Dune")
        self.assertEqual(result, expected)

    @patch("library_app.api_lookup.requests.get")
    def test_invalid_json_response(self, mock_get):
        mock_get.return_value.json.side_effect = (requests.exceptions.JSONDecodeError("Invalid JSON", "", 0))
        result = lookup_book("Dune")
        self.assertIsNone(result)

if __name__ == "__main__":
    unittest.main()