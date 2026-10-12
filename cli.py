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

            if answer == 1:
                self._handle_add_book()
            else:
                print('Доделать')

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
        print('10 - Очистить все')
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
        print('8 - Статистика книги')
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
            return
        author = self._ask_str('Введите автора: ')
        if author is None:
            return
        year = self._ask_int('Введите год издания книги: ')
        if year is None:
            return
        if year <=0 and year > 2026:
            return
        isbn = input('ISBN книги (Enter чтобы пропустить): ')
        if isbn and isbn != 'Неизвестен':
            if self.book_service.get_by_isbn(isbn):
                return

        genre = input('Введите жанр книги (Enter чтобы пропустить): ')
        if not genre or genre.isdigit():
            return

        total = self._ask_int('Введите количество книг: ')
        if total is None:
            return

        book = self.book_service.add(title, author, year, isbn, genre, total)
        if book is None:
            print('Не удалось добавить книгу. Выход.')
            return
        print('Добавлено')
        self._show_book(book)