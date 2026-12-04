library = {
    "Python101": "Available",
    "DataScience": "Available",
    "Algorithms": "Available"
}

while True:
    print("1 - Add Book")
    print("2 - Borrow Book")
    print("3 - Return Book")
    print("4 - View All Books")
    print("5 - Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        book_name = input("Enter the name of the book to add: ")
        if book_name in library:
            print(f"{book_name} already exists in the library.")
        else:
            library[book_name] = "Available"
            print(f"{book_name} has been added to the library.")
    elif choice == "2":
        book_name = input("Enter the name of the book to borrow: ")
        if book_name in library and library[book_name] == "Available":
            library[book_name] = "Borrowed"
            print(f"You have borrowed {book_name}.")
        else:
            print(f"{book_name} is not available for borrowing.")
    elif choice == "3":
        book_name = input("Enter the name of the book to return: ")
        if book_name in library and library[book_name] == "Borrowed":
            library[book_name] = "Available"
            print(f"You have returned {book_name}.")
        else:
            print(f"{book_name} was not borrowed or does not exist in the library.")
    elif choice == "4":
        print("Library Books:")
        for book, status in library.items():
            print(f"{book}: {status}")
    elif choice == "5":
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please try again.")