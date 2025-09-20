import json
from rich.console import Console
from rich.table import Table

# rich console for styled output
console = Console()

# file to store books
FILE = "library.json"

# load existing data
def load_data():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

# save to file
def save_data(library):
    with open(FILE, "w") as f:
        json.dump(library, f, indent=4)

# add a new book
def add_book(library):
    print("\n--- Add a new book ---")
    title = input("Title: ").strip()
    author = input("Author: ").strip()
    year = input("Year: ").strip()
    genre = input("Genre: ").strip()
    read = input("Read already? (yes/no): ").lower().startswith("y")

    book = {
        "title": title,
        "author": author,
        "year": int(year) if year.isdigit() else year,
        "genre": genre,
        "read": read
    }
    library.append(book)
    save_data(library)
    print("Book added!\n")

# remove a book
def remove_book(library):
    title = input("Enter book title to remove: ").strip()
    for book in library:
        if book["title"].lower() == title.lower():
            library.remove(book)
            save_data(library)
            print("Book removed.\n")
            return
    print("Book not found.\n")

# search
def search_books(library):
    keyword = input("Search by title/author: ").strip().lower()
    found = [b for b in library if keyword in b["title"].lower() or keyword in b["author"].lower()]

    if not found:
        print("No results.\n")
        return

    print("\nSearch results:")
    for b in found:
        status = "Read" if b["read"] else "Unread"
        print(f"- {b['title']} by {b['author']} ({b['year']}) [{status}]")
    print()

# display all
def show_books(library):
    if not library:
        print("Library is empty.\n")
        return

    table = Table(title="My Library")
    table.add_column("Title", style="cyan")
    table.add_column("Author", style="magenta")
    table.add_column("Year", style="yellow")
    table.add_column("Genre", style="green")
    table.add_column("Status", style="bold")

    for b in library:
        status = "✔ Read" if b["read"] else "✖ Unread"
        table.add_row(b["title"], b["author"], str(b["year"]), b["genre"], status)

    console.print(table)

# update
def update_book(library):
    title = input("Book title to update: ").strip()
    for b in library:
        if b["title"].lower() == title.lower():
            print("Press Enter to keep the same value.")
            new_title = input(f"Title [{b['title']}]: ") or b['title']
            new_author = input(f"Author [{b['author']}]: ") or b['author']
            new_year = input(f"Year [{b['year']}]: ") or b['year']
            new_genre = input(f"Genre [{b['genre']}]: ") or b['genre']
            new_read = input(f"Read (yes/no) [{ 'yes' if b['read'] else 'no' }]: ")

            b["title"] = new_title
            b["author"] = new_author
            b["year"] = new_year
            b["genre"] = new_genre
            b["read"] = True if new_read.lower().startswith("y") else b["read"]

            save_data(library)
            print("Book updated!\n")
            return
    print("Book not found.\n")

# stats
def stats(library):
    total = len(library)
    read = sum(1 for b in library if b["read"])
    percent = (read / total * 100) if total > 0 else 0

    print("\n--- Stats ---")
    print(f"Total books: {total}")
    print(f"Read: {read}")
    print(f"Read %: {percent:.2f}%\n")

# menu
def main():
    library = load_data()

    while True:
        print("\n--- Library Menu ---")
        print("1. Add book")
        print("2. Remove book")
        print("3. Search")
        print("4. Show all")
        print("5. Update book")
        print("6. Stats")
        print("7. Exit")

        choice = input("Choice: ").strip()

        if choice == "1":
            add_book(library)
        elif choice == "2":
            remove_book(library)
        elif choice == "3":
            search_books(library)
        elif choice == "4":
            show_books(library)
        elif choice == "5":
            update_book(library)
        elif choice == "6":
            stats(library)
        elif choice == "7":
            save_data(library)
            print("Library saved. Goodbye!\n")
            break
        else:
            print("Invalid option.\n")


if __name__ == "__main__":
    main()
