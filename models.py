from dataclasses import dataclass, field
from datetime import datetime, timedelta
from multiprocessing.resource_tracker import register


@dataclass
class Book:
    id: int
    title: str
    author: str
    year: int
    isbn: str
    genre: str
    total_copies: int
    available_copies: int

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
        if not self.is_available():
            return False
        self.available_copies -= 1
        return True

    def return_copy(self):
        if self.available_copies >= self.total_copies:
            return False
        self.available_copies += 1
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
            total_copies=data.get('total_copies', 0),
            available_copies=data.get('available_copies', 0)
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
            f'Дата и время регистрации: {self.registered_at}'
        )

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
            phone=data.get('phone', 'Неизвестен'),
            registered_at=datetime.strptime(registered, "%Y-%m-%d %H:%M:%S") if registered else None
        )

@dataclass
class Loan:
    id: int
    book_id: int
    reader_id: int
    borrowed_at: datetime
    due_date: datetime
    returned_at: datetime | None = None

    def __str__(self):
        return (
            f'| ID: {self.id}\n'
            f'| ID книги: {self.book_id}\n'
            f'| ID читателя: {self.reader_id}\n'
            f'| Выдана: {self.borrowed_at}\n'
            f'| Срок сдачи: {self.due_time}\n'
            f'| Возвращена: {self.returned_at}'
        )

    def is_returned(self):
        if self.is_returned():
            return False
        self.returned_at = datetime.now()
        return True

    def is_overdue(self):
        if self.is_returned():
            return False
        return self.due_date < datetime.now()

    def return_book(self):
        self.returned_at = datetime.now()

    def extend(self, days):
        if self.is_returned():
            return False
        if days <= 0:
            return False
        days_delta = timedelta(days=days)
        self.due_time += days_delta
        return True

    def to_dict(self):
        return {
            'id': self.id,
            'book_id': self.book_id,
            'reader_id': self.reader_id,
            'borrowed_at': self.borrowed_at,
            'due_date': self.due_time,
            'returned_at': self.returned_at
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
            borrowed_at=datetime.strptime(borrowed, "%Y-%m-%d %H:%M:%S") if borrowed else None,
            due_date=datetime.strptime(due, "%Y-%m-%d %H:%M:%S") if due else None,
            returned_at=datetime.strptime(returned_at, "%Y-%m-%d %H:%M:%S") if returned_at else None
        )





