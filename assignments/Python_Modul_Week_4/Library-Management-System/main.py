from pathlib import Path
from library_app.book import Magazine, Novel
from library_app.library import Library
from library_app.user import User

DATA_FILE = Path("data/library.json")


def seed_catalog(library: Library) -> None:
    if library.books:
        return
    library.add_book(Novel("B001", "Dune", "Frank Herbert", 1965, "Science Fiction"))
    library.add_book(Magazine("B002", "Science", "Editorial Team", 2026, 4))


def load_initial_library() -> Library:
    library = Library("Community Library")
    if not DATA_FILE.exists():
        seed_catalog(library)
        return library
    library.load(str(DATA_FILE))
    return library


def auth_menu(library: Library):
    while True:
        print("\n1 - Log in\n2 - Create account\n0 - Exit")
        choice = input("Choice: ").strip()
        if choice == "0":
            return None
        if choice not in {"1", "2"}:
            print("Invalid choice.")
            continue

        name = input("Username: ").strip()
        password = input("Password: ").strip()

        if choice == "1":
            user = library.login(name, password)
            if user is not None:
                return user
            print("Incorrect username or password.")
        else:
            user = User(name, password)
            if library.add_user(user):
                print("Account created.")
                return user
            print("Could not create account.")


def run_menu(library: Library, user: User) -> None:
    while True:
        print(
            "\n1 - List all books"
            "\n2 - Borrow a book"
            "\n3 - Return a book"
            "\n4 - Show my borrowed books"
            "\n5 - Save and exit"
        )
        choice = input("Choice: ").strip()

        if choice == "1":
            print(library.show_all_books())
        elif choice == "2":
            book = library.get_book(input("Book ID: ").strip())
            if book is None:
                print("Book not found.")
            elif user.borrow_book(book):
                print("Book borrowed.")
            else:
                print("Could not borrow book.")
        elif choice == "3":
            book = library.get_book(input("Book ID: ").strip())
            if book is None:
                print("Book not found.")
            elif user.return_book(book):
                print("Book returned.")
            else:
                print("You do not have this book.")
        elif choice == "4":
            print(user.list_borrowed_books())
        elif choice == "5":
            try:
                library.save(str(DATA_FILE))
            except Exception as exc:
                print(f"Save failed, did not exit: {exc}")
                continue
            print("Saved.")
            break
        else:
            print("Invalid choice.")


def main() -> None:
    try:
        library = load_initial_library()
    except Exception as exc:
        print(f"Could not load data: {exc}")
        return

    user = auth_menu(library)
    if user is not None:
        run_menu(library, user)

if __name__ == "__main__":
    main()