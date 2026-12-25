import json
import os
import tempfile

from .book import Book, Novel, Magazine
from .user import User

BOOK_TYPES = {"book": Book, "novel": Novel, "magazine": Magazine}
EXTRA_FIELDS = {"book": [], "novel": ["genre"], "magazine": ["issue"]}


def save_library(library, file):
    data = {
        "name": library.name,
        "books": [book.to_dict() for book in library.books],
        "users": [user.to_dict() for user in library.users],
    }
    # Convert to text before touching the disk, so unserializable data fails early.
    try:
        text = json.dumps(data, indent=2, ensure_ascii=False)
    except TypeError as error:
        raise ValueError(f"Library data cannot be saved as JSON: {error}") from error

    folder = os.path.dirname(file) or "."
    os.makedirs(folder, exist_ok=True)

    # Write to a temp file first, so a failed save never damages the real file.
    fd, temp_path = tempfile.mkstemp(dir=folder, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
        os.replace(temp_path, file)
    except BaseException:
        if os.path.exists(temp_path):
            os.remove(temp_path)
        raise


def load_library(library, file):
    if not os.path.exists(file):
        return  # first run

    with open(file, encoding="utf-8") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError as error:
            raise ValueError(f"Library file is not valid JSON: {error}") from error

    try:
        name, books, users = _build_objects(data)
    except (KeyError, TypeError, AttributeError) as error:
        raise ValueError(f"Library file is corrupted: {error}") from error

    # Only touch the library after everything has been validated.
    library.name = name
    library.books = books
    library.users = users


def _check(condition, message):
    if not condition:
        raise ValueError(f"Library file is invalid: {message}")


def _same_name(first, second):
    return first.strip().casefold() == second.strip().casefold()


def _build_objects(data):
    _check(isinstance(data, dict), "the top level must be a JSON object")
    name = data.get("name")
    _check(isinstance(name, str) and name.strip(), "the library name is missing")
    _check(isinstance(data.get("books"), list), "'books' must be a list")
    _check(isinstance(data.get("users"), list), "'users' must be a list")

    books = {}
    book_records = {}
    for record in data["books"]:
        book = _build_book(record)
        _check(book.book_id not in books, f"duplicate book ID {book.book_id!r}")
        books[book.book_id] = book
        book_records[book.book_id] = record

    users = {}
    for record in data["users"]:
        user = _build_user(record)
        key = user.name.strip().casefold()
        _check(key not in users, f"duplicate user name {user.name!r}")
        users[key] = user

        for book_id in record["borrowed_books"]:
            _check(book_id in books, f"{user.name!r} borrowed unknown book {book_id!r}")
            saved = book_records[book_id]
            _check(
                saved["is_borrowed"] and _same_name(saved["borrowed_by"], user.name),
                f"book {book_id!r} is not recorded as borrowed by {user.name!r}",
            )
            # Reuse User's logic so the book and the user stay in sync.
            _check(user.borrow_book(books[book_id]), f"book {book_id!r} is borrowed twice")

    for book_id, record in book_records.items():
        if record["is_borrowed"]:
            _check(books[book_id].is_borrowed, f"book {book_id!r} has no matching borrower")

    return name, list(books.values()), list(users.values())


def _build_book(record):
    _check(isinstance(record, dict), "each book must be a JSON object")
    book_type = record.get("type")
    _check(book_type in BOOK_TYPES, f"unknown book type {book_type!r}")
    book_id = record.get("book_id")
    _check(isinstance(book_id, str) and book_id.strip(), "a book ID is missing")

    fields = ["title", "author", "publication_year"] + EXTRA_FIELDS[book_type]
    for field in fields:
        _check(field in record, f"book {book_id!r} is missing {field!r}")

    _check(isinstance(record.get("is_borrowed"), bool), f"book {book_id!r}: 'is_borrowed' must be true or false")
    borrowed_by = record.get("borrowed_by")
    if record["is_borrowed"]:
        _check(isinstance(borrowed_by, str), f"book {book_id!r}: 'borrowed_by' must be a user name")
    else:
        _check(borrowed_by is None, f"book {book_id!r} is available but has a borrower")

    # Books start as available; borrowing is restored later through User.borrow_book().
    try:
        return BOOK_TYPES[book_type](book_id, *(record[field] for field in fields))
    except (TypeError, ValueError, AttributeError) as error:
        raise ValueError(f"Library file is invalid: book {book_id!r}: {error}") from error


def _build_user(record):
    _check(isinstance(record, dict), "each user must be a JSON object")
    name = record.get("name")
    password = record.get("password")
    _check(isinstance(name, str) and name.strip(), "a user name is missing")
    _check(isinstance(password, str) and password, f"user {name!r} has no password")
    _check(isinstance(record.get("borrowed_books"), list), f"user {name!r}: 'borrowed_books' must be a list")

    try:
        return User(name, password)
    except (TypeError, ValueError) as error:
        raise ValueError(f"Library file is invalid: user {name!r}: {error}") from error
