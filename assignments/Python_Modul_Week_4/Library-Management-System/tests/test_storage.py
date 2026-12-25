import copy
import json
import os
import tempfile
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from library_app.book import Book, Magazine, Novel
from library_app.storage import load_library, save_library
from library_app.user import User

# Matches the JSON example in the Scrum plan.
PLAN_EXAMPLE = {
    "name": "Community Library",
    "books": [
        {"book_id": "B001", "type": "novel", "title": "Dune",
         "author": "Frank Herbert", "publication_year": 1965,
         "genre": "Science Fiction", "is_borrowed": True, "borrowed_by": "Alex"},
        {"book_id": "B002", "type": "magazine", "title": "Science",
         "author": "Editorial Team", "publication_year": 2026,
         "issue": 4, "is_borrowed": False, "borrowed_by": None},
        {"book_id": "B003", "type": "book", "title": "Clean Code",
         "author": "Robert C. Martin", "publication_year": 2008,
         "is_borrowed": False, "borrowed_by": None},
    ],
    "users": [
        {"name": "Alex", "password": "demo-pass", "borrowed_books": ["B001"]},
        {"name": "Sam", "password": "demo-pass", "borrowed_books": []},
    ],
}


def make_library(name="Empty"):
    # storage only needs these three attributes, so Library itself is not required.
    return SimpleNamespace(name=name, books=[], users=[])


class StorageTestCase(unittest.TestCase):
    def setUp(self):
        temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(temp_dir.cleanup)
        self.folder = os.path.join(temp_dir.name, "data")
        self.file = os.path.join(self.folder, "library.json")

    def write_file(self, content):
        os.makedirs(self.folder, exist_ok=True)
        with open(self.file, "w", encoding="utf-8") as f:
            f.write(content if isinstance(content, str) else json.dumps(content))

    def read_file(self):
        with open(self.file, encoding="utf-8") as f:
            return f.read()


class TestSaveLibrary(StorageTestCase):
    def test_save_creates_folder_and_matches_schema(self):
        library = make_library("Community Library")
        novel = Novel("B001", "Dune", "Frank Herbert", 1965, "Science Fiction")
        magazine = Magazine("B002", "Science", "Editorial Team", 2026, 4)
        user = User("Alex", "demo-pass")
        library.books = [novel, magazine]
        library.users = [user]
        self.assertTrue(user.borrow_book(novel))

        save_library(library, self.file)

        data = json.loads(self.read_file())
        self.assertEqual(data["name"], "Community Library")
        self.assertEqual([b["book_id"] for b in data["books"]], ["B001", "B002"])
        self.assertEqual(data["books"][0]["type"], "novel")
        self.assertEqual(data["books"][0]["genre"], "Science Fiction")
        self.assertEqual(data["books"][0]["borrowed_by"], "Alex")
        self.assertEqual(data["books"][1]["type"], "magazine")
        self.assertIsNone(data["books"][1]["borrowed_by"])
        self.assertEqual(data["users"][0]["borrowed_books"], ["B001"])

    def test_failed_save_keeps_old_file(self):
        self.write_file("original content")

        with patch("library_app.storage.os.replace", side_effect=OSError("disk full")):
            with self.assertRaises(OSError):
                save_library(make_library(), self.file)

        self.assertEqual(self.read_file(), "original content")
        self.assertEqual(os.listdir(self.folder), ["library.json"])


class TestLoadLibrary(StorageTestCase):
    def test_missing_file_leaves_library_unchanged(self):
        library = make_library()
        load_library(library, self.file)
        self.assertEqual(library.name, "Empty")
        self.assertEqual(library.books, [])
        self.assertEqual(library.users, [])

    def test_load_plan_example_restores_types_and_references(self):
        self.write_file(PLAN_EXAMPLE)
        library = make_library()

        load_library(library, self.file)

        self.assertEqual(library.name, "Community Library")
        dune, science, clean_code = library.books
        self.assertIsInstance(dune, Novel)
        self.assertEqual(dune.genre, "Science Fiction")
        self.assertIsInstance(science, Magazine)
        self.assertEqual(str(science.issue), "4")
        self.assertIs(type(clean_code), Book)

        alex, sam = library.users
        self.assertTrue(dune.is_borrowed)
        self.assertIs(dune.borrowed_by, alex)
        self.assertEqual(alex.borrowed_books, [dune])
        self.assertFalse(science.is_borrowed)
        self.assertEqual(sam.borrowed_books, [])

    def test_save_then_load_round_trip(self):
        self.write_file(PLAN_EXAMPLE)
        original = make_library()
        load_library(original, self.file)
        save_library(original, self.file)

        restored = make_library()
        load_library(restored, self.file)

        self.assertEqual(
            [book.to_dict() for book in restored.books],
            [book.to_dict() for book in original.books],
        )
        self.assertEqual(
            [user.to_dict() for user in restored.users],
            [user.to_dict() for user in original.users],
        )

    def test_invalid_json_raises_value_error(self):
        self.write_file("{not valid json")
        with self.assertRaises(ValueError):
            load_library(make_library(), self.file)

    def test_inconsistent_data_raises_and_keeps_library(self):
        def broken(change):
            data = copy.deepcopy(PLAN_EXAMPLE)
            change(data)
            return data

        cases = {
            "top level is a list": [],
            "unknown book type": broken(lambda d: d["books"][2].update(type="comic")),
            "missing title": broken(lambda d: d["books"][2].pop("title")),
            "novel without genre": broken(lambda d: d["books"][0].pop("genre")),
            "duplicate book ID": broken(lambda d: d["books"][1].update(book_id="B001")),
            "duplicate user name": broken(lambda d: d["users"][1].update(name="alex")),
            "borrowed unknown book": broken(lambda d: d["users"][1]["borrowed_books"].append("B999")),
            "borrower mismatch": broken(lambda d: d["books"][0].update(borrowed_by="Sam")),
            "borrowed book without user": broken(lambda d: d["users"][0].update(borrowed_books=[])),
            "available book with borrower": broken(lambda d: d["books"][1].update(borrowed_by="Sam")),
            "user without password": broken(lambda d: d["users"][1].update(password="")),
        }
        for description, data in cases.items():
            with self.subTest(description):
                self.write_file(data)
                library = make_library()
                with self.assertRaises(ValueError):
                    load_library(library, self.file)
                self.assertEqual(library.name, "Empty")
                self.assertEqual(library.books, [])
                self.assertEqual(library.users, [])


if __name__ == "__main__":
    unittest.main()
