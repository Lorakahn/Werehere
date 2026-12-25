from typing import Any

class User:
    def __init__(self, name: str, password: str, borrowed_books=None):
        self.name = name
        self.password = password
        self.borrowed_books = list(borrowed_books) if borrowed_books is not None else []

    def borrow_book(self, book) -> bool:
        if book is None or book in self.borrowed_books:
            return False
        if getattr(book, "is_borrowed", False) or getattr(book, "borrowed_by", None) is not None:
            return False

        if book.borrow(self):
            self.borrowed_books.append(book)
            return True
        return False

    def return_book(self, book) -> bool:
        if book is None or book not in self.borrowed_books:
            return False
        if getattr(book, "borrowed_by", None) is not self:
            return False

        if book.return_book():
            self.borrowed_books.remove(book)
            return True
        return False

    def list_borrowed_books(self) -> str:
        if not self.borrowed_books:
         return f"Hi {self.name}, you currently have no borrowed books."

        lines = [f"Hi {self.name}, here are your borrowed books:"]
        for index, book in enumerate(self.borrowed_books, start=1):
            if hasattr(book, "show_info"):
                lines.append(f"  {index}. {book.show_info()}")
            elif isinstance(book, dict):
                title = book.get("title", "Unknown Title")
                book_id = book.get("book_id", "N/A")
                lines.append(f"  {index}. [{book_id}] {title}")
            else:
                title = getattr(book, "title", str(book))
                book_id = getattr(book, "book_id", "N/A")
                lines.append(f"  {index}. [{book_id}] {title}")

        return "\n".join(lines)

    def to_dict(self) -> dict[str, Any]:
     return {
        "name": self.name,
        "password": self.password,
        "borrowed_books": [
            book.get("book_id")
            if isinstance(book, dict)
            else getattr(book, "book_id", book)
            for book in self.borrowed_books
        ],
    }