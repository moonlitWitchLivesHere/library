
from models import Reader
class ReaderService:
    def __init__(self, storage):
        self.storage = storage
        self.readers_path = 'readers.json'
        self.readers = storage.load(self.readers_path, Reader)
        self.loan_service = None

    def set_loan_service(self, loan_service):
        self.loan_service = loan_service

    def register(self, name=None, email=None, phone=None):
        if not isinstance(name, str) or not name.strip():
            return None

        if not isinstance(email, str):
            return None

        if not email.strip() or '@' not in email.strip() or ' ' in email.strip():
               return None

        if phone is not None and not isinstance(phone, str):
            return None

        if self.get_by_email(email.strip()):
            return None

        reader = Reader(
            id=max([reader.id for reader in self.readers]) + 1 if self.readers else 1,
            name=name.strip(),
            email=email.strip().lower(),
            phone=phone.strip() if phone and phone else None
        )
        self.readers.append(reader)
        self._save()
        return reader

    def get(self, reader_id):
        if reader_id is None:
            return None
        for reader in self.readers:
            if reader.id == reader_id:
                return reader
        return None

    def get_by_email(self, email):
        if not isinstance(email, str) or not email.strip():
            return None

        for reader in self.readers:
            if reader.email.lower() == email.lower():
                return reader

        return None

    def list_all(self):
        return self.readers.copy()

    def update(self, reader_id, name=None, email=None, phone=None):
        reader = self.get(reader_id)

        if reader is None:
            return False

        if email is not None:
            if not isinstance(email, str) or '@' not in email.strip():
                return False

            another_reader = self.get_by_email(email)

            if another_reader is not None and another_reader.id != reader.id:
                return False

        if not reader.update(name=name, email=email, phone=phone):
            return False

        self._save()
        return True

    def delete(self, reader_id):
        if reader_id is None:
            return False

        reader = self.get(reader_id)

        if reader is None:
            return False

        if self.loan_service is not None:
            active_ones = self.loan_service.find_active_by_reader(reader_id)

            if active_ones:
                return False

        self.readers.remove(reader)
        self._save()
        return True

    def _save(self):
        self.storage.save(self.readers, self.readers_path)

    def search(self, word):
        if not word:
            return []

        return [
            reader for reader in self.readers
            if word.lower() in reader.name.lower() or word.lower() in reader.email.lower()
        ]

    def find_by_name(self, name):
        if not name:
            return []

        return [reader for reader in self.readers
                if reader.name.lower() == name.lower()]


