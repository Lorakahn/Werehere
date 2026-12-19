import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from library_app.file_handler import (
    export_to_csv,
    import_from_csv,
    load_library,
    save_library,
)


class TestFileHandler(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        self.books = [
            {
                "title": "Dune",
                "author": "Frank Herbert",
                "year": 1965,
                "genre": "Science Fiction",
            }
        ]

    def test_load_library(self):
        path = self.folder / "library.json"
        path.write_text(json.dumps(self.books), encoding="utf-8")
        self.assertEqual(load_library(path), self.books)

    def test_load_missing_library(self):
        self.assertEqual(load_library(self.folder / "missing.json"), [])

    def test_load_corrupted_library(self):
        path = self.folder / "library.json"
        path.write_text("invalid JSON", encoding="utf-8")
        self.assertEqual(load_library(path), [])

    def test_load_library_with_non_list_data(self):
        path = self.folder / "library.json"
        path.write_text("{}", encoding="utf-8")
        self.assertEqual(load_library(path), [])

    def test_load_library_converts_legacy_year(self):
        path = self.folder / "library.json"
        path.write_text(json.dumps([dict(self.books[0], year="1965")]), encoding="utf-8")
        self.assertEqual(load_library(path), self.books)

    def test_load_library_with_invalid_book(self):
        path = self.folder / "library.json"
        path.write_text(json.dumps([dict(self.books[0], year=True)]), encoding="utf-8")
        self.assertEqual(load_library(path), [])

    def test_save_library(self):
        path = self.folder / "data" / "library.json"
        save_library(path, self.books)
        self.assertEqual(json.loads(path.read_text(encoding="utf-8")), self.books)

    def test_export_to_csv(self):
        path = self.folder / "data" / "library.csv"
        export_to_csv(self.books, path)
        self.assertEqual(
            path.read_text(encoding="utf-8").splitlines(),
            ["title,author,year,genre", "Dune,Frank Herbert,1965,Science Fiction"],
        )

    def test_export_empty_library(self):
        path = self.folder / "library.csv"
        export_to_csv([], path)
        self.assertEqual(
            path.read_text(encoding="utf-8").splitlines(), ["title,author,year,genre"]
        )

    def test_import_from_csv(self):
        path = self.folder / "library.csv"
        path.write_text(
            "title,author,year,genre\nDune,Frank Herbert,1965,Science Fiction\n",
            encoding="utf-8",
        )
        self.assertEqual(import_from_csv(path), self.books)

    def test_import_missing_csv(self):
        self.assertEqual(import_from_csv(self.folder / "missing.csv"), [])

    def test_import_rejects_invalid_csv(self):
        path = self.folder / "library.csv"
        for contents in (
            "title,author,year\nDune,Frank Herbert,1965\n",
            "title,author,year,genre\nDune,Frank Herbert,1965\n",
            "title,author,year,genre\nDune,Frank Herbert,,Science Fiction\n",
            "title,author,year,genre\n"
            "Dune,Frank Herbert,1965,Science Fiction\n"
            "1984,George Orwell,unknown,Dystopian\n",
        ):
            with self.subTest(contents=contents):
                path.write_text(contents, encoding="utf-8")
                self.assertEqual(import_from_csv(path), [])


if __name__ == "__main__":
    unittest.main()
