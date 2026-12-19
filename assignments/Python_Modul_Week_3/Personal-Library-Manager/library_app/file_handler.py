import csv
import json
import os
from tempfile import NamedTemporaryFile


BOOK_FIELDS = ("title", "author", "year", "genre")


def _validate_book(book):
    if not isinstance(book, dict) or any(field not in book for field in BOOK_FIELDS):
        raise ValueError("A book must contain title, author, year, and genre.")

    title, author, year, genre = (book[field] for field in BOOK_FIELDS)
    if not all(isinstance(value, str) for value in (title, author, genre)):
        raise ValueError("Title, author, and genre must be text.")
    if not title.strip():
        raise ValueError("Book title cannot be empty.")
    if isinstance(year, str):
        try:
            year = int(year)
        except ValueError:
            raise ValueError("Year must be a whole number.") from None
    if type(year) is not int:
        raise ValueError("Year must be a whole number.")

    return {"title": title, "author": author, "year": year, "genre": genre}


def load_library(filepath, *, strict=False):
    """Load JSON books, returning [] on errors unless strict mode is requested."""
    try:
        if not os.path.exists(filepath):
            return []

        with open(filepath, "r", encoding="utf-8") as file:
            books = json.load(file)

        if not isinstance(books, list):
            raise ValueError("Library data must be a list.")

        return [_validate_book(book) for book in books]
    except FileNotFoundError:
        return []
    except (ValueError, OSError) as error:
        if strict:
            raise
        print(f"Error: Could not load the library: {error}")
        return []


def save_library(filepath, books, *, create_only=False):
    """Save validated books as JSON; create_only never overwrites a file."""
    validated_books = [_validate_book(book) for book in books]

    folder = os.path.dirname(filepath)
    if folder:
        os.makedirs(folder, exist_ok=True)

    if create_only:
        with open(filepath, "x", encoding="utf-8") as file:
            json.dump(validated_books, file, indent=4, ensure_ascii=False)
        return

    temporary_path = None
    try:
        with NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=folder or ".", delete=False
        ) as file:
            temporary_path = file.name
            json.dump(validated_books, file, indent=4, ensure_ascii=False)
        os.replace(temporary_path, filepath)
        temporary_path = None
    finally:
        if temporary_path is not None:
            os.unlink(temporary_path)
    print("Library saved successfully.")


def export_to_csv(books, filepath):
    """Export validated books with a header, even when the library is empty."""
    validated_books = [_validate_book(book) for book in books]

    folder = os.path.dirname(filepath)
    if folder:
        os.makedirs(folder, exist_ok=True)

    with open(filepath, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=BOOK_FIELDS)
        writer.writeheader()
        writer.writerows(validated_books)

    print("Library exported to CSV successfully.")


def import_from_csv(filepath):
    """Import a CSV only if its header and all its rows are valid."""
    try:
        with open(filepath, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file, strict=True)
            if tuple(reader.fieldnames or ()) != BOOK_FIELDS:
                raise ValueError("Expected CSV header: title,author,year,genre.")
            books = []

            for row in reader:
                try:
                    if None in row or None in row.values():
                        raise ValueError("Expected four columns.")
                    books.append(_validate_book(row))
                except ValueError as error:
                    raise ValueError(f"CSV line {reader.line_num}: {error}") from None

            return books

    except FileNotFoundError:
        print(f"Error: CSV file not found: {filepath}")
        return []
    except (csv.Error, ValueError, OSError) as error:
        print(f"Error: Could not import the CSV file: {error}")
        return []
