
import os

from library_app.book_operations import (
    add_book,
    view_books,
    search_books,
    delete_book
)

from library_app.file_handler import (
    export_to_csv,
    import_from_csv,
    load_library,
    save_library,
)

from library_app.api_lookup import lookup_book


# File paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

DATA_FILE = os.path.join(DATA_DIR, "library.json")
CSV_FILE = os.path.join(DATA_DIR, "library.csv")


def main_menu():
    print("\n===== PERSONAL LIBRARY MANAGER =====")
    print("1. Add a book")
    print("2. View all books")
    print("3. Search books")
    print("4. Delete a book")
    print("5. Export library to CSV")
    print("6. Import books from CSV")
    print("7. Search book using Open Library API (Bonus)")
    print("8. Exit")

    choice = input("Choose an option (1-8): ").strip()
    return choice


def save_changes(books):
    try:
        save_library(DATA_FILE, books)
    except (OSError, ValueError) as error:
        print(f"Error: Could not save the library: {error}")
        return False
    return True


def main():
    if not os.path.exists(DATA_FILE):
        try:
            save_library(DATA_FILE, [], create_only=True)
        except FileExistsError:
            pass
        except OSError as error:
            print(f"Error: Could not create the library: {error}")
            return

    try:
        books = load_library(DATA_FILE, strict=True)
    except (ValueError, OSError) as error:
        print(f"Error: Could not load the library: {error}")
        return

    print(f"\nWelcome! {len(books)} book(s) loaded.")

    while True:
        choice = main_menu()

        if choice == "1":
            updated_books = add_book(books.copy(), lookup=lookup_book)
            if len(updated_books) > len(books) and save_changes(updated_books):
                books = updated_books

        elif choice == "2":
            view_books(books)

        elif choice == "3":
            search_books(books)

        elif choice == "4":
            updated_books = books.copy()
            delete_book(updated_books)
            if len(updated_books) < len(books) and save_changes(updated_books):
                books = updated_books

        elif choice == "5":
            try:
                export_to_csv(books, CSV_FILE)
            except (OSError, ValueError) as error:
                print(f"Error: Could not export the library: {error}")

        elif choice == "6":
            imported_books = import_from_csv(CSV_FILE)

            if imported_books:
                updated_books = books + imported_books
                if save_changes(updated_books):
                    books = updated_books
                    print(f"{len(imported_books)} book(s) imported successfully.")
            else:
                print("No books were imported.")

        elif choice == "7":
            title = input("Enter book title: ").strip()

            if not title:
                print("Book title cannot be empty.")
                continue

            book = lookup_book(title)

            if book is not None:
                print("\nBook found:")

                for key, value in book.items():
                    print(f"{key}: {value}")
            else:
                print("No book information found.")

        elif choice == "8":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
