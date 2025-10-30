from database.connection import DatabaseConnection
from entities.book import Book
from repositories.base_repository import BaseRepository


class BookRepository(BaseRepository):
    def __init__(self, db_config):
        self.db_config = db_config

    def add(self, book:Book):
        with DatabaseConnection(**self.db_config) as cursor:
            cursor.execute("INSERT INTO books (title, author, year) VALUES (%s, %s, %s) RETURNING id;",
                           (book.title, book.author, book.year))
            book._id = cursor.fetchone()["id"]
        return book

    def get(self, book_id) -> Book | None:
        with DatabaseConnection(**self.db_config) as cursor:
            cursor.execute("SELECT * FROM books WHERE id = %s;", (book_id,))
            row = cursor.fetchone()
            if not row:
                return None
            return Book(
                row["title"],
                row["author"],
                row["year"],
                row["id"]
            )

    def get_by_title(self, title):
        with DatabaseConnection(**self.db_config) as cursor:
            cursor.execute("SELECT * FROM books WHERE title LIKE %s;", (title,))
            row = cursor.fetchone()
            if not row:
                return None
            return Book(
                row["title"],
                row["author"],
                row["year"],
                row["id"]
            )

    def get_all(self):
        with DatabaseConnection(**self.db_config) as cursor:
            cursor.execute("SELECT * FROM books;")
            rows = cursor.fetchall()
            return [Book(r["title"], r["author"], r["year"], r["id"]) for r in rows]

    def delete(self, book_id):
        with DatabaseConnection(**self.db_config) as cursor:
            cursor.execute("DELETE FROM books WHERE id = %s;", (book_id,))