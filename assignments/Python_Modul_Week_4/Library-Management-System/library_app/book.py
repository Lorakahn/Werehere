from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

if TYPE_CHECKING:
    from library_app.user import User


class Book:
    """Base class representing a library item with a required unique identifier."""

    def __init__(
        self,
        book_id: str,
        title: str,
        author: str,
        publication_year: int,
        is_borrowed: bool = False,
        borrowed_by: Optional[User] = None,
    ) -> None:
        self.book_id = book_id
        self.title = title
        self.author = author
        self.publication_year = publication_year
        self._is_borrowed = False
        self._borrowed_by: Optional[User] = None

        if borrowed_by is not None:
            self.borrowed_by = borrowed_by
        elif is_borrowed:
            self._is_borrowed = True

    @staticmethod
    def _validate_non_empty(value: str, field_name: str) -> str:
        if not isinstance(value, str):
            raise TypeError(f"{field_name} must be a string.")
        cleaned = value.strip()
        if not cleaned:
            raise ValueError(f"{field_name} cannot be empty.")
        return cleaned

    @property
    def book_id(self) -> str:
        """Return the unique identifier of the book."""
        return self._book_id

    @book_id.setter
    def book_id(self, value: str) -> None:
        self._book_id = self._validate_non_empty(value, "book_id")

    @property
    def title(self) -> str:
        return self._title

    @title.setter
    def title(self, value: str) -> None:
        self._title = self._validate_non_empty(value, "Title")

    @property
    def author(self) -> str:
        return self._author

    @author.setter
    def author(self, value: str) -> None:
        self._author = self._validate_non_empty(value, "Author")

    @property
    def publication_year(self) -> int:
        return self._publication_year

    @publication_year.setter
    def publication_year(self, value: int) -> None:
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("Publication year must be an integer.")
        if value <= 0:
            raise ValueError("Publication year must be a positive integer.")
        self._publication_year = value

    @property
    def is_borrowed(self) -> bool:
        return self._is_borrowed

    @property
    def borrowed_by(self) -> Optional[User]:
        """Return the User instance who borrowed the book, if any."""
        return self._borrowed_by

    @borrowed_by.setter
    def borrowed_by(self, value: Optional[User]) -> None:
        if value is None:
            self._borrowed_by = None
            self._is_borrowed = False
            return
        if not hasattr(value, "name"):
            raise TypeError("borrowed_by must be a User instance or None.")
        self._borrowed_by = value
        self._is_borrowed = True

    def show_info(self) -> str:
        borrower_name = self.borrowed_by.name if self.borrowed_by is not None else "Unknown"
        status = f"Borrowed by {borrower_name}" if self.is_borrowed else "Available"
        return (
            f"[{self.book_id}] {self.title} - {self.author} "
            f"({self.publication_year}) [{status}]"
        )

    def borrow(self, user: User) -> bool:
        """Mark the book as borrowed by the given User."""
        if self.is_borrowed or user is None:
            return False
        self.borrowed_by = user
        return True

    def return_book(self) -> bool:
        """Mark the book as returned and clear borrower reference."""
        if not self.is_borrowed and self.borrowed_by is None:
            return False
        self.borrowed_by = None
        return True

    def to_dict(self) -> dict[str, Any]:
        """Serialize the book into a JSON-compatible dictionary."""
        return {
            "type": self.__class__.__name__.lower(),
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "publication_year": self.publication_year,
            "is_borrowed": self.is_borrowed,
            "borrowed_by": self.borrowed_by.name if self.borrowed_by is not None else None,
        }

    @classmethod
    def from_dict(
        cls,
        data: dict[str, Any],
        users_by_name: Optional[dict[str, User]] = None,
    ) -> Book:
        """Deserialize a Book, Novel, or Magazine from a JSON dictionary."""
        book_type = str(data.get("type", "book")).lower()
        borrower_name = data.get("borrowed_by")
        borrower_user = (
            users_by_name.get(borrower_name)
            if (users_by_name is not None and isinstance(borrower_name, str))
            else None
        )

        common: dict[str, Any] = {
            "book_id": data["book_id"],
            "title": data["title"],
            "author": data["author"],
            "publication_year": data["publication_year"],
            "is_borrowed": bool(data.get("is_borrowed", False)),
            "borrowed_by": borrower_user,
        }

        if book_type == "novel":
            return Novel(genre=data.get("genre", "General"), **common)
        if book_type == "magazine":
            return Magazine(issue=int(data.get("issue", 1)), **common)
        return cls(**common)


class Novel(Book):
    """Subclass representing a novel with a genre."""

    def __init__(
        self,
        book_id: str,
        title: str,
        author: str,
        publication_year: int,
        genre: str,
        is_borrowed: bool = False,
        borrowed_by: Optional[User] = None,
    ) -> None:
        super().__init__(book_id, title, author, publication_year, is_borrowed, borrowed_by)
        self.genre = genre

    @property
    def genre(self) -> str:
        return self._genre

    @genre.setter
    def genre(self, value: str) -> None:
        self._genre = self._validate_non_empty(value, "Genre")

    def show_info(self) -> str:
        return f"[Novel | Genre: {self.genre}] {super().show_info()}"

    def to_dict(self) -> dict[str, Any]:
        data = super().to_dict()
        data["type"] = "novel"
        data["genre"] = self.genre
        return data


class Magazine(Book):
    """Subclass representing a magazine with an integer issue number."""

    def __init__(
        self,
        book_id: str,
        title: str,
        author: str,
        publication_year: int,
        issue: int,
        is_borrowed: bool = False,
        borrowed_by: Optional[User] = None,
    ) -> None:
        super().__init__(book_id, title, author, publication_year, is_borrowed, borrowed_by)
        self.issue = issue

    @property
    def issue(self) -> int:
        return self._issue

    @issue.setter
    def issue(self, value: int) -> None:
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("Issue must be an integer.")
        if value <= 0:
            raise ValueError("Issue must be a positive integer.")
        self._issue = value

    def show_info(self) -> str:
        return f"[Magazine | Issue: {self.issue}] {super().show_info()}"

    def to_dict(self) -> dict[str, Any]:
        data = super().to_dict()
        data["type"] = "magazine"
        data["issue"] = self.issue
        return data
