from entities.book import Book
from repositories.book_repository import BookRepository


class BookService:
    def __init__(self, book_repository: BookRepository):
        self.book_repository = book_repository

    def add_new_book(self, title:str, author:str, year:int):
        book = Book(title, author, year)
        return self.book_repository.add(book)

    def get_book_by_id(self, book_id):
        return self.book_repository.get(book_id)

    def get_book_by_title(self, title):
        return self.book_repository.get_by_title(title)

    def show_books(self):
        return self.book_repository.get_all()

    def delete_book(self, book_id):
        return self.book_repository.delete(book_id)