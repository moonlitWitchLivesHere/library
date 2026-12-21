from dataclasses import dataclass, field
from datetime import datetime, timedelta
from pprint import pformat


@dataclass
class Book:
    id: int
    title: str
    author: str
    year: int
    isbn: str
    genre: str
    total_copies: int
    available_copies: int | None = None

    def __post_init__(self):
        if self.available_copies is None:
            self.available_copies = self.total_copies

        if self.total_copies < 0:
            raise ValueError("total_copies не может быть отрицательным")
        if self.available_copies < 0:
            raise ValueError("available_copies не может быть отрицательным")
        if self.available_copies > self.total_copies:
            raise ValueError("available_copies не может быть больше total_copies")

    def __str__(self):
        return (
            f'| ID книги: {self.id}\n'
            f'| Название книги: {self.title}\n'
            f'| Автор книги: {self.author}\n'
            f'| Год выпуска книги: {self.year}\n'
            f'| Уникальный номер книги: {self.isbn}\n'
            f'| Жанр книги: {self.genre}\n'
            f'| Всего копий в библиотеке: {self.total_copies}\n'
            f'| Количество доступных книг: {self.available_copies}'
        )

    def is_available(self):
        return self.available_copies > 0

    def borrow_copy(self):
        if self.available_copies <= 0:
            return False
        self.available_copies -= 1
        return True

    def return_copy(self):
        if self.available_copies >= self.total_copies:
            return False
        self.available_copies += 1
        return True

    def update(self, title=None, author=None, year=None, isbn=None, genre=None):
        if title is not None:
            if not isinstance(title, str) or not title.strip():
                return False

        if author is not None:
            if not isinstance(author, str) or not author.strip():
                return False

        if year is not None:
            if (
                    not isinstance(year, int)
                    or isinstance(year, bool)
                    or year < 0
                    or year > datetime.now().year
            ):
                return False

        if isbn is not None:
            if not isinstance(isbn, str) or not isbn.strip():
                return False

        if genre is not None:
            if not isinstance(genre, str) or not genre.strip():
                return False

        if title is not None:
            self.title = title.strip()

        if author is not None:
            self.author = author.strip()

        if year is not None:
            self.year = year

        if isbn is not None:
            self.isbn = isbn.strip()

        if genre is not None:
            self.genre = genre.strip()

        return True

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'author': self.author,
            'year': self.year,
            'isbn': self.isbn,
            'genre': self.genre,
            'total_copies': self.total_copies,
            'available_copies': self.available_copies
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            id=data.get('id', 0),
            title=data.get('title', 'Неизвестен'),
            author=data.get('author', 'Неизвестен'),
            year=data.get('year', 0),
            isbn=data.get('isbn', 'Неизвестен'),
            genre=data.get('genre', 'Неизвестен'),
            total_copies=data.get('total_copies', 1),
            available_copies=data.get('available_copies', None)
        )

@dataclass
class Reader:
    id: int
    name: str
    email: str
    phone: str
    registered_at: datetime = field(default_factory=datetime.now)

    def __str__(self):
        return (
            f'ID: {self.id}\n'
            f'Имя: {self.name}\n'
            f'Почта: {self.email}\n'
            f'Номер телефона: {self.phone}\n'
            f'Дата и время регистрации: {self.registered_at.strftime("%d/%m/%Y %H:%M")}'
        )
    def update(self, name=None, email=None, phone=None):
        if name is not None:
            if not isinstance(name, str) or not name.strip():
                return False

        if email is not None:
            if '@' not in email or not email.strip() or ' ' in email.strip():
                return False


        if phone is not None and not isinstance(phone, str):
            return False

        if name is not None:
            self.name = name.strip()

        if email is not None:
            self.email = email.strip().casefold()

        if phone is not None:
            self.phone = phone.strip() or None

        return True

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'registered_at': self.registered_at.strftime("%Y-%m-%d %H:%M:%S") if self.registered_at else None
        }

    @classmethod
    def from_dict(cls, data):
        registered = data.get('registered_at')
        return cls(
            id=data.get('id', 0),
            name=data.get('name', 'Неизвестно'),
            email=data.get('email', 'Неизвестно'),
            phone=data.get('phone', None),
            registered_at=datetime.strptime(registered, "%Y-%m-%d %H:%M:%S") if registered else datetime.now()
        )

@dataclass
class Loan:
    id: int
    book_id: int
    reader_id: int
    borrowed_at: datetime = field(default_factory=datetime.now)
    due_date: datetime = field(default_factory=lambda: datetime.now() + timedelta(days=14))
    returned_at: datetime | None = None

    def __str__(self):
        result =  (
            f'| ID выдачи: {self.id}\n'
            f'| ID книги: {self.book_id}\n'
            f'| ID читателя: {self.reader_id}\n'
            f'| Выдана: {self.borrowed_at.strftime("%d/%m/%Y %H:%M")}\n'
            f'| Срок сдачи: {self.due_date.strftime("%d/%m/%Y %H:%M")}'
                )
        if self.returned_at:
            result += f'\n| Возвращена: {self.returned_at.strftime("%d/%m/%Y %H:%M")}'
        else:
            result += f'\n| Статус: НА РУКАХ'
            if self.is_overdue():
                result += f'\n| ПРОСРОЧЕНА'
        return result

    def is_returned(self):
        return self.returned_at is not None

    def is_overdue(self):
        if self.returned_at:
            return False
        return self.due_date < datetime.now()

    def return_book(self):
        if self.is_returned():
            return False
        self.returned_at = datetime.now()
        return True

    def extend(self, days):
        if self.is_returned():
            return False

        if days <= 0 or not isinstance(days, int) or isinstance(days, bool):
            return False

        days_delta = timedelta(days=days)
        self.due_date += days_delta
        return True

    def to_dict(self):
        return {
            'id': self.id,
            'book_id': self.book_id,
            'reader_id': self.reader_id,
            'borrowed_at': self.borrowed_at.strftime("%Y-%m-%d %H:%M:%S"),
            'due_date': self.due_date.strftime("%Y-%m-%d %H:%M:%S"),
            'returned_at': self.returned_at.strftime("%Y-%m-%d %H:%M:%S") if self.returned_at else None,
        }

    @classmethod
    def from_dict(cls, data):
        borrowed = data.get('borrowed_at')
        due = data.get('due_date')
        returned_at = data.get('returned_at')

        return cls(
            id=data.get('id', 0),
            book_id = data.get('book_id', 0),
            reader_id = data.get('reader_id', 0),
            borrowed_at=datetime.strptime(borrowed, "%Y-%m-%d %H:%M:%S") if borrowed else datetime.now(),
            due_date=datetime.strptime(due, "%Y-%m-%d %H:%M:%S") if due else datetime.now() + timedelta(days=14),
            returned_at=datetime.strptime(returned_at, "%Y-%m-%d %H:%M:%S") if returned_at else None
        )





