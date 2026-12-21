from operator import iadd

from models import Book
from datetime import datetime

class BookService:
    def __init__(self, storage):
        self.storage = storage
        self.books_path = 'books.json'
        self.books = storage.load(self.books_path, Book)
        self.loan_storage = None


    def set_loan_service(self, loan_service):
        self.loan_storage = loan_service

    def add(self, title, author, year, isbn=None, genre=None, total_copies=None):
        if not isinstance(title, str) or not title.strip():
            return None

        if not isinstance(author, str) or not author.strip():
            return None

        if (
                not isinstance(year, int)
                or isinstance(year, bool)
                or year < 0
                or year > datetime.now().year
        ):
            return None

        if total_copies is None:
            total_copies = 1

        if (
            not isinstance(total_copies, int)
            or isinstance(total_copies, bool)
            or total_copies <= 0
        ):
            return None

        if isbn is not None and not isinstance(isbn, str):
            return None

        if genre is not None and not isinstance(genre, str):
            return None

        isbn = isbn.strip() if isbn and isbn.strip() else 'Неизвестен'
        genre = genre.strip() if genre and genre.strip() else 'Неизвестен'

        if isbn != 'Неизвестен' and self.get_by_isbn(isbn):
            return None

        book = Book(
            id=max([book.id for book in self.books]) + 1 if self.books else 1,
            title=title.strip(),
            author=author.strip(),
            year=year,
            isbn=isbn,
            genre=genre,
            total_copies=total_copies
        )

        self.books.append(book)
        self._save()
        return book

    def get(self, book_id):
        if book_id is None:
            return None
        for book in self.books:
            if book.id == book_id:
                return book
        return None

    def get_by_isbn(self, isbn):
        if not isinstance(isbn, str) or not isbn.strip():
            return None

        for book in self.books:
            if book.isbn == isbn: # тут вроде не нужно приводить к одному регистру, но могу ошибаться
                return book
        return None

    def list_all(self):
        return self.books.copy()

    def update(self, book_id, title=None, author=None, year=None, isbn=None, genre=None):
        book = self.get(book_id)

        if book is None:
            return False

        if isbn is not None:
            if not isinstance(isbn, str) or not isbn.strip():
                return False
        if isbn.strip() != 'неизвестен':
            existing_book = self.get_by_isbn(isbn.strip())

            if existing_book is not None and existing_book.id != book.id:
                return False

        if not book.update(title=title, author=author, year=year, isbn=isbn, genre=genre):
            return False

        self._save()
        return True

    def delete(self, book_id):
        if book_id is None:
            return False

        book = self.get(book_id)

        if book is None:
            return False

        if self.loan_storage is not None:
            active_loans = self.loan_storage.find_active_by_book(book_id)

            if active_loans:
                return False

        self.books.remove(book)
        self._save()
        return True

    def _save(self):
        self.storage.save(self.books, self.books_path)

    def search(self, word):
        if not word:
            return []
        return [
            book for book in self.books
            if word.lower() in book.title.lower() or word.lower() in book.author.lower()
        ]

    def find_by_author(self, author):
        if author is None:
            return []
        return [book for book in self.books if book.author.lower() == author.lower()]

    def find_by_genre(self, genre):
        if genre is None:
            return []
        return [book for book in self.books if book.genre.lower() == genre.lower()]

    def find_available(self):
        return [book for book in self.books if book.is_available()]

    def find_by_year_range(self, start, end):
        if start <= end:
            return [book for book in self.books if start <= book.year <= end]
        return []

    def sort_by_title(self):
        return sorted(self.books, key=lambda book: book.title.lower())

    def sort_by_author(self):
        return sorted(self.books, key=lambda book: book.author.lower())

    def sort_by_year(self, reverse=False):
        return sorted(self.books, key=lambda book: book.year, reverse=reverse)

    def borrow_copy(self, book_id):
        book = self.get(book_id)
        if not book:
            return False
        if not book.borrow_copy():
            return False
        self._save()
        return True

    def return_copy(self, book_id):
        book = self.get(book_id)
        if not book:
            return False
        if not book.return_copy():
            return False
        self._save()
        return True


