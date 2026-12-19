import unittest
from io import StringIO
from unittest.mock import Mock, patch

from library_app.book_operations import add_book, delete_book, search_books, view_books


class TestBookOperations(unittest.TestCase):
    def setUp(self):
        self.book = {
            "title": "Dune",
            "author": "Frank Herbert",
            "year": 1965,
            "genre": "Science Fiction",
        }

    @patch("builtins.input", side_effect=["Dune", "Frank Herbert", "1965", "Science Fiction"])
    def test_add_book(self, mock_input):
        self.assertEqual(add_book([]), [self.book])

    @patch("builtins.print")
    @patch("builtins.input", side_effect=["Dune", "Frank Herbert", "unknown", "1965", "Science Fiction"])
    def test_add_book_retries_invalid_year(self, mock_input, mock_print):
        self.assertEqual(add_book([]), [self.book])
        mock_print.assert_any_call("Please enter a valid whole number for the year.")

    @patch("builtins.input", side_effect=["Dune", "y", "Science Fiction"])
    def test_add_book_uses_lookup_author_and_year(self, mock_input):
        lookup = Mock(return_value=self.book)
        self.assertEqual(add_book([], lookup=lookup), [self.book])
        lookup.assert_called_once_with("Dune")

    @patch(
        "builtins.input",
        side_effect=["Dune", "y", "Frank Herbert", "1965", "Science Fiction"],
    )
    def test_add_book_falls_back_to_manual_entry(self, mock_input):
        lookup = Mock(return_value=None)
        self.assertEqual(add_book([], lookup=lookup), [self.book])
        lookup.assert_called_once_with("Dune")

    @patch("builtins.input", return_value=" ")
    def test_add_book_with_empty_title(self, mock_input):
        self.assertEqual(add_book([]), [])

    @patch("builtins.input", return_value=" dune ")
    def test_add_duplicate_book(self, mock_input):
        self.assertEqual(add_book([self.book]), [self.book])

    @patch("sys.stdout", new_callable=StringIO)
    def test_view_books(self, output):
        view_books([self.book])
        self.assertIn("Dune", output.getvalue())
        self.assertIn("Frank Herbert", output.getvalue())

    @patch("builtins.print")
    def test_view_empty_library(self, mock_print):
        view_books([])
        mock_print.assert_called_once_with("Book list is empty.")

    @patch("builtins.print")
    @patch("builtins.input", return_value="dun")
    def test_search_by_title(self, mock_input, mock_print):
        search_books([self.book])
        self.assertIn("Dune", mock_print.call_args.args[0])

    @patch("builtins.print")
    @patch("builtins.input", return_value=" HERBERT ")
    def test_search_by_author(self, mock_input, mock_print):
        search_books([self.book])
        self.assertIn("Dune", mock_print.call_args.args[0])

    @patch("builtins.print")
    @patch("builtins.input", return_value="1984")
    def test_search_no_match(self, mock_input, mock_print):
        search_books([self.book])
        mock_print.assert_called_once_with("No books found matching '1984'.")

    @patch("builtins.input", return_value=" dune ")
    def test_delete_book(self, mock_input):
        books = [self.book, {"title": "Dune Messiah"}]
        delete_book(books)
        self.assertEqual(books, [{"title": "Dune Messiah"}])

    @patch("builtins.input", return_value="1984")
    def test_delete_missing_book(self, mock_input):
        books = [self.book]
        delete_book(books)
        self.assertEqual(books, [self.book])


if __name__ == "__main__":
    unittest.main()
