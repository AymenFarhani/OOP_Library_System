from database.config import DB_CONFIG
from database.db_initializer import DatabaseInitializer
from repositories.book_repository import BookRepository
from services.book_service import BookService


def main():
    # Initialize database tables
    DatabaseInitializer(DB_CONFIG).initialize_all()

    book_repository = BookRepository(DB_CONFIG)
    book_service = BookService(book_repository)

    print("=== Book System ===")
    while True:
        choice = input("(A)dd, (L)ist, (Q)uit, (D)elete, (T)itle, (I)d").lower()
        if choice == 'a':
            title = input("Title:")
            author = input("Author: ")
            year = input("Year: ")
            book = book_service.add_new_book(title, author, year)
            print(f"Add {book}")
        elif choice == 'l':
            for b in book_service.show_books():
                print(b)
        elif choice == 'i':
            book = book_service.get_book_by_id(int(input("Book ID: ")))
            print(book)
        elif choice == 't':
            book = book_service.get_book_by_title(input("Title: "))
            print(book)
        elif choice == 'd':
            book_service.delete_book(int(input("Book ID: ")))
        elif choice == 'q':
            break
        else:
            print("Invalid choice")


if __name__ == '__main__':
    main()
