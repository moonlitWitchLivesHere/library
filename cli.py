from turtledemo.clock import display_date_time

from book_service import BookService
from reader_service import ReaderService
from loan_service import LoanService

class CLI:
    def __init__(self, book_service, reader_service,loan_service):
        self.book_service = book_service
        self.reader_service = reader_service
        self.loan_service = loan_service

    def run(self):
        while True:
            self._show_menu()
            answer = self._ask_int('Введите число из предложенных выше: ')
            if answer is None:
                continue

            if answer == 0:
                print('Вы выходите из программы.')
                break
            if answer == 1:
                self._handle_books()
            elif answer == 2:
                self._handle_readers()
            elif answer == 3:
                self._handle_loans()
            else:
                print('Нет такого варианта.')

    def _handle_books(self):
        while True:
            self._show_books_menu()
            answer = self._ask_int('Введите число из предложенных выше: ')
            if answer is None:
                continue

            if answer == 0:
                print('Вы выходите из программы.')
                break
            elif answer == 1:
                self._handle_add_book()
            elif answer == 2:
                self._handle_list_books()
            elif answer == 3:
                self._handle_search_books()
            elif answer == 4:
                self._handle_find_by_author()
            elif answer == 5:
                self._handle_find_by_genre()
            elif answer == 6:
                self._handle_find_available()
            elif answer == 7:
                self._handle_sort_books()
            elif answer == 8:
                self._handle_update_book()
            elif answer == 9:
                self._handle_delete_book()
            else:
                print('Доделать')

    def _handle_readers(self):
        while True:
            self._show_readers_menu()
            choice = self._ask_int("Выбери: ")
            if choice is None:
                continue
            if choice == 0:
                break
            elif choice == 1:
                self._handle_register_reader()
            elif choice == 2:
                self._handle_list_readers()
            elif choice == 3:
                self._handle_search_readers()
            elif choice == 4:
                self._handle_update_reader()
            elif choice == 5:
                self._handle_delete_reader()
            else:
                print("Нет такого пункта.")

    def _handle_loans(self):
        while True:
            self._show_loans_menu()
            choice = self._ask_int("Выбери: ")
            if choice is None:
                continue
            if choice == 0:
                break
            elif choice == 1:
                self._handle_borrow_book()
            elif choice == 2:
                self._handle_return_book()
            elif choice == 3:
                self._handle_extend_loan()
            elif choice == 4:
                self._handle_list_active()
            elif choice == 5:
                self._handle_list_overdue()
            elif choice == 6:
                self._handle_reader_history()
            elif choice == 7:
                self._handle_book_history()
            else:
                print("Нет такого пункта.")

    def _show_menu(self):
        print('Вы в главном меню!')
        print('Варианты меню: ')
        print('1 - Книги')
        print('2 - Читатели')
        print('3 - Выдачи')
        print('0 - Выход')

    def _show_books_menu(self):
        print('Вы в меню книг!')
        print('Варианты ответа: ')
        print('1 - Добавить')
        print('2 - Показать все')
        print('3 - Найти')
        print('4 - По автору')
        print('5 - По жанру')
        print('6 - Только доступные')
        print('7 - Сортировать')
        print('8 - Обновить')
        print('9 - Удалить')
        print('0 - Назад')

    def _show_readers_menu(self):
        print('Вы в меню читателей!')
        print('Варианты ответа: ')
        print("1 - Зарегистрировать")
        print("2 - Показать всех")
        print("3 - Найти")
        print("4 - Обновить")
        print('5 - Удалить')
        print('0 - Назад')

    def _show_loans_menu(self):
        print('Вы в меню выдач!')
        print('Варианты ответа: ')
        print('1 - Выдать книгу')
        print('2 - Вернуть книгу')
        print('3 - Продлить')
        print('4 - Активные выдачи')
        print('5 - Просроченные')
        print('6 - История читателя')
        print('7 - История книги')
        print('0 - Назад')

    def _ask_int(self, prompt):
        value = input(prompt).strip()
        try:
            return int(value)
        except ValueError:
            print('Введите число!')
            return None

    def _ask_str(self, prompt):
        value = input(prompt).strip()
        if not value:
            print('Пустой ввод')
            return None
        return value

    def _show_book(self, book):
        print(book)
        print('-' * 30)

    def _show_books(self, books):
        if not books:
            print('Книг нет.')
        for book in books:
            self._show_book(book)

    def _show_reader(self, reader):
        print(reader)
        print('-' * 30)

    def _show_readers(self, readers):
        if not readers:
            print('Читателей нет.')
        for reader in readers:
            self._show_reader(reader)

    def _show_loan(self, loan):
        print(loan)
        print('-' * 30)

    def _show_loans(self, loans):
        if not loans:
            print('Выдач нет.')
        for loan in loans:
            self._show_loan(loan)

    def _handle_list_books(self):
        books = self.book_service.list_all()
        self._show_books(books)

    def _handle_add_book(self):
        title = self._ask_str('Введите название книги: ')
        if title is None:
            print("Отменено.")
            return
        author = self._ask_str('Введите автора: ')
        if author is None:
            print("Отменено.")
            return
        year = self._ask_int('Введите год издания книги: ')
        if year is None:
            print("Отменено.")
            return

        if year <=0 and year > 2026:
            return

        isbn = input('ISBN книги (Enter чтобы пропустить): ').strip() or None

        genre = input('Введите жанр книги (Enter чтобы пропустить): ').strip() or None

        total = self._ask_int('Введите количество книг: ')
        if total:
            try:
                total_copies = int(total)
            except ValueError:
                print('Это не число. Ставлю 1.')
                total_copies = 1
        else:
            total_copies = 1

        book = self.book_service.add(title=title, author=author, year=year, isbn=isbn, genre=genre, total_copies=total_copies)
        if book is None:
            print('Не удалось добавить книгу. Выход.')
            return
        print('Добавлено')
        self._show_book(book)

    def _handle_search_books(self):
        word = self._ask_str('Введите слово для поиска в авторах/книгах')
        if word is None:
            return
        result = self.book_service.search(word)
        self._show_books(result)

    def _handle_find_by_author(self):
        word = self._ask_str('Введите автора для поиска: ')
        if word is None:
            return
        result = self.book_service.find_by_author(word)
        self._show_books(result)

    def _handle_find_by_genre(self):
        word = self._ask_str('Введите жанр для поиска: ')
        if word is None:
            return
        result = self.book_service.find_by_genre(word)
        self._show_books(result)

    def _handle_find_available(self):
        books = self.book_service.find_available()
        self._show_books(books)

    def _handle_sort_books(self):
        print('Варианты сортировки: ')
        print('1 - По названию')
        print('2 - По автору')
        print('3 - По году')
        word = self._ask_int('Введите вариант сортировки книг: ')
        if word == 1:
            result = self.book_service.sort_by_title()
        elif word == 2:
            result = self.book_service.sort_by_author()
        elif word == 3:
            result = self.book_service.sort_by_year()
        else:
            print('нет такого варианта ответа!')
            return
        self._show_books(result)


    def _handle_update_book(self):
        book_id = self._ask_int('Введите ID книги для обновления: ')
        if book_id is None:
            return

        title = input('Введите новое название книги: (Enter чтобы пропустить) ').strip() or None
        author = input('Введите автора книги: (Enter чтобы пропустить) ').strip() or None
        demo_year = input('Введите год издания книги: (Enter чтобы пропустить) ').strip()
        if demo_year:
            try:
                year = int(demo_year)
            except ValueError:
                print('Не число. Год не обновить.')
                year = None
        else:
            year = None
        isbn = input('Введите ISBN книги: (Enter чтобы пропустить) ').strip() or None
        genre = input('Введите жанр книги: (Enter чтобы пропустить) ').strip() or None
        if self.book_service.update(book_id, title=title, author=author, year=year, isbn=isbn, genre=genre):
            print('Обновлено')
        else:
            print('Не удалось обновить книгу')


    def _handle_delete_book(self):
        book_id = self._ask_int('Введите ID книги для удаления: ')
        if book_id is None:
            return
        result = self.loan_service.find_active_by_book(book_id)
        if result:
            print("Книга на руках, нельзя удалить")
            return
        if self.book_service.delete(book_id):
            print('Удалено')
        else:
            print('Не найдена')

    def _handle_register_reader(self):
        name = self._ask_str('Введите имя читателя для добавления:')
        if name is None:
            return
        email = self._ask_str('Введите электронную почту: ')
        if email is None:
            return
        phone = input('Введите номер телефона:  (Enter чтобы пропустить) ').strip() or None

        reader = self.reader_service.register(name, email, phone)
        if reader is None:
            print("Не удалось (дубль или плохие данные)")
            return
        print('Читатель зарегистрирован.')
        self._show_reader(reader)

    def _handle_list_readers(self):
        readers = self.reader_service.list_all()
        self._show_readers(readers)

    def _handle_search_readers(self):
        word = self._ask_str('Введите имя для поиска')
        if word is None:
                return
        result = self.reader_service.search(word)
        self._show_readers(result)

    def _handle_update_reader(self):
        reader_id = self._ask_int('Введите ID пользователя')
        if reader_id is None:
            return

        name = input('Введите новое имя пользователя: ').strip() or None
        email = input('Введите почту: ').strip() or None
        phone = input('Введите телефон: ').strip() or None


        if self.reader_service.update(reader_id, name=name, email=email, phone=phone):
            print('Обновлено')
            return
        print("Не удалось обновить (читателя нет, email занят или данные плохие).")

    def _handle_delete_reader(self):
        reader_id = self._ask_int('Введите ID для удаления')
        if reader_id is None:
            return
        result = self.loan_service.find_active_by_reader(reader_id)
        if result:
            print('Не удается удалить, у пользователя есть активные выдачи! ')
            return

        if self.reader_service.delete(reader_id):
            print('Удалено')
            return
        print("Читатель не найден.")

    def _handle_borrow_book(self):
        book_id = self._ask_int('Введите ID книги: ')
        if book_id is None:
            return

        reader_id = self._ask_int('Введите ID читателя: ')
        if reader_id is None:
            return

        days_demo = input('Введите желаемый срок хранения книги: ').strip()
        if days_demo:
            try:
                days = int(days_demo)
            except ValueError:
                print('Это не число. Ставлю 14.')
                days = 14
        else:
            days = 14

        loan = self.loan_service.borrow_book(book_id=book_id, reader_id=reader_id, days=days)
        if loan is None:
            print("Не удалось выдать (нет книги, читателя или свободных копий).")
            return
        print("Книга выдана.")
        self._show_loan(loan)

    def _handle_return_book(self):
        loan_id = self._ask_int('Введите ID выдачи: ')
        if loan_id is None:
            return

        if self.loan_service.return_book(loan_id):
            print('Возвращено')
            return
        print("Не найдено или уже возвращено")

    def _handle_extend_loan(self):
        loan_id = self._ask_int('Введите ID выдачи: ')
        if loan_id is None:
            return

        days_demo = input('Введите количество дней: ')
        if days_demo:
            try:
                days = int(days_demo)
            except ValueError:
                print('Не число. Ставлю 7 дней.')
                days = 7
        else:
            days = 7


        if self.loan_service.extend_loan(loan_id=loan_id, days=days):
            print("Продлено")
            return
        print("Не удалось")

    def _handle_list_active(self):
        loans = self.loan_service.find_active()
        self._show_loans(loans)

    def _handle_list_overdue(self):
        loans = self.loan_service.find_overdue()
        self._show_loans(loans)

    def _handle_reader_history(self):
        reader_id = self._ask_int('Введите ID читателя: ')
        if reader_id is None:
            return

        loans = self.loan_service.find_by_reader(reader_id)
        self._show_loans(loans)

    def _handle_book_history(self):
        book_id = self._ask_int('Введите ID книги:')
        if book_id is None:
            return

        loans = self.loan_service.find_by_book(book_id)
        self._show_loans(loans)

