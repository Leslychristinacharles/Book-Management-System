# Book Management System

books = {}

def add_book():
    book_id = input("Enter Book ID: ")
    title = input("Enter Book Title: ")
    books[book_id] = {"title": title, "issued": False}
    print("Book added successfully!\n")

def view_books():
    if not books:
        print("No books available.\n")
    else:
        print("Book List:")
        for book_id, info in books.items():
            status = "Issued" if info["issued"] else "Available"
            print(f"ID: {book_id}, Title: {info['title']}, Status: {status}")
        print()

def search_book():
    book_id = input("Enter Book ID to search: ")
    if book_id in books:
        info = books[book_id]
        status = "Issued" if info["issued"] else "Available"
        print(f"Title: {info['title']}, Status: {status}\n")
    else:
        print("Book not found.\n")

def issue_book():
    book_id = input("Enter Book ID to issue: ")
    if book_id in books and not books[book_id]["issued"]:
        books[book_id]["issued"] = True
        print("Book issued successfully!\n")
    else:
        print("Book not available or not found.\n")

def return_book():
    book_id = input("Enter Book ID to return: ")
    if book_id in books and books[book_id]["issued"]:
        books[book_id]["issued"] = False
        print("Book returned successfully!\n")
    else:
        print("Invalid return.\n")

while True:
    print("---- Book Management System ----")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        view_books()
    elif choice == "3":
        search_book()
    elif choice == "4":
        issue_book()
    elif choice == "5":
        return_book()
    elif choice == "6":
        print("Exiting program...")
        break
    else:
        print("Invalid choice!\n")