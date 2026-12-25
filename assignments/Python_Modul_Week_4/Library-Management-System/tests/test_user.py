from library_app.book import Book, Magazine, Novel
from library_app.user import User

alice = User("Alice", "pass123")
bob = User("Bob", "secret456")

novel = Novel("N-1", "1984", "George Orwell", 1949, "Dystopia")
magazine = Magazine("M-2", "National Geographic", "Editorial", 2026, "Dec 2026")
book = Book("B-3", "Clean Architecture", "Robert C. Martin", 2017)

# 1. Successful borrow updates both User and Book
assert alice.borrow_book(novel) is True
assert novel in alice.list_borrowed_books()
assert novel.is_borrowed is True
assert novel.borrowed_by is alice

# 2. Rejected borrow: already borrowed by Alice -> Bob gets False, state unchanged
assert bob.borrow_book(novel) is False
assert novel not in bob.list_borrowed_books()
assert novel.borrowed_by is alice

# 3. Rejected borrow: Alice already holds the same book -> False, no duplicate in list
assert alice.borrow_book(novel) is False
assert len(alice.borrowed_books) == 1

# 4. Rejected return: Bob cannot return Alice's book -> False, state unchanged
assert bob.return_book(novel) is False
assert novel in alice.borrowed_books
assert novel.is_borrowed is True
assert novel.borrowed_by is alice

# 5. Rejected return: Alice cannot return an unborrowed book -> False
assert alice.return_book(book) is False

# 6. Successful return resets Book and removes from Alice's list
assert alice.return_book(novel) is True
assert novel not in alice.list_borrowed_books()
assert novel.is_borrowed is False
assert novel.borrowed_by is None

# 7. Serialization check
alice.borrow_book(magazine)
assert alice.to_dict() == {
    "name": "Alice",
    "password": "pass123",
    "borrowed_book_ids": ["M-2"],
}

print("All User + Book integration tests passed!")