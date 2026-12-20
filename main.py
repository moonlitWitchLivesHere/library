from storage import Storage
from book_service import BookService
from reader_service import ReaderService
from loan_service import LoanService
from cli import CLI


def main():
    # 1. Хранилище — базовое, ни от кого не зависит
    storage = Storage()

    # 2. Сервисы, которым нужен только Storage
    book_service = BookService(storage)
    reader_service = ReaderService(storage)

    # 3. LoanService — зависит от BookService и ReaderService
    loan_service = LoanService(storage, book_service, reader_service)
    book_service.set_loan_service(loan_service)
    reader_service.set_loan_service(loan_service)
    # 4. CLI — получает все три сервиса
    cli = CLI(book_service, reader_service, loan_service)

    # 5. Запуск
    cli.run()


if __name__ == "__main__":
    main()