from datetime import datetime, timedelta
from models import Loan
from models import Book
from models import Reader
class LoanService:
    def __init__(self, storage, book_service, reader_service):
        self.storage = storage
        self.loans_path = 'loans.json'
        self.loans = storage.load(self.loans_path, Loan)
        self.book_service = book_service
        self.reader_service = reader_service

    def get(self, loan_id):
        if loan_id is None:
            return None
        for loan in self.loans:
            if loan.id == loan_id:
                return loan
        return None

    def list_all(self):
        return self.loans.copy()

    def _save(self):
        self.storage.save(self.loans, self.loans_path)

    def _has_overdue(self, reader_id):
        for loan in self.loans:
            if loan.reader_id == reader_id and loan.is_overdue():
                return True
        return False

    def borrow_book(self, book_id, reader_id, days=14):
        if (
                not isinstance(days, int)
                or isinstance(days, bool)
                or days <= 0
        ):
            return None

        book = self.book_service.get(book_id)

        if book is None:
                return None

        reader = self.reader_service.get(reader_id)

        if reader is None:
            return None

        if not book.is_available():
            return None

        if self._has_overdue(reader_id):
            return None

        if not book.borrow_copy():
            return None

        now = datetime.now()

        loan = Loan(
            id=max([loan.id for loan in self.loans]) + 1 if self.loans else 1,
            book_id=book_id,
            reader_id=reader_id,
            borrowed_at=now,
            due_date=now + timedelta(days=days),
            returned_at=None,
        )

        self.loans.append(loan)
        self._save()

        return loan

    def return_book(self, loan_id):
        if loan_id is None:
            return False

        loan = self.get(loan_id)\

        if loan is None or loan.is_returned():
            return False

        book = self.book_service.get(loan.book_id)

        if book is None:
            return False

        if not loan.return_book():
            return False

        if not self.book_service.return_copy(loan.book_id):
            loan.returned_at = None
            return False

        self._save()
        return True

    def extend_loan(self, loan_id, days):
        if loan_id is None:
            return False

        if not isinstance(days, int) or days <= 0 or isinstance(days, bool):
            return None

        loan = self.get(loan_id)

        if loan is None:
            return False

        if not loan.extend(days):
            return False

        self._save()
        return True

    def find_active(self):
        return [loan for loan in self.loans if not loan.is_returned()]

    def find_by_reader(self, reader_id):
        if reader_id is None:
            return []
        return [loan for loan in self.loans if loan.reader_id == reader_id]

    def find_by_book(self, book_id):
        if book_id is None:
            return []
        return [loan for loan in self.loans if loan.book_id == book_id]

    def find_overdue(self):
        return [loan for loan in self.loans if loan.is_overdue()]

    def find_active_by_reader(self, reader_id):
        if reader_id is None:
            return []
        return [loan for loan in self.loans if loan.reader_id == reader_id and not loan.is_returned()]

    def find_active_by_book(self, book_id):
        if book_id is None:
            return []
        return [
            loan for loan in self.loans
            if loan.book_id == book_id and not loan.is_returned()
        ]

    def count_active(self):
        return len(self.find_active())

    def count_by_reader(self, reader_id):
        return len(self.find_active_by_reader(reader_id))

    def count_by_book(self, book_id):
        return len(self.find_active_by_book(book_id))

    def popular_books(self, top_n=5):
        counts = {}
        for loan in self.loans:
            counts[loan.book_id] = counts.get(loan.book_id, 0) + 1
        sorted_books = sorted(counts.items(), key=lambda x: x[1], reverse=True)
        return sorted_books[:top_n]






