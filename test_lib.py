from models import Reader
from storage import Storage
from reader_service import ReaderService


print("=== Создаю хранилище и сервис ===")
storage = Storage()
service = ReaderService(storage)

# Начинаем с чистого листа
service.readers = []
service._save()
print("OK\n")


print("=== Тест 1: зарегистрировать читателя ===")
reader = service.register(
    name="Иван Иванов",
    email="ivan@example.com",
    phone="+7-900-111-22-33",
)
print(f"Результат: {reader}")
print(f"Ожидание: читатель создан, id=1")
print()


print("=== Тест 2: получить по id ===")
found = service.get(1)
print(f"Результат: {found}")
print(f"Ожидание: тот же читатель")
print()


print("=== Тест 3: получить несуществующего ===")
missing = service.get(999)
print(f"Результат: {missing}")
print(f"Ожидание: None")
print()


print("=== Тест 4: зарегистрировать второго ===")
reader2 = service.register(
    name="Мария Петрова",
    email="maria@example.com",
    phone="+7-900-444-55-66",
)
print(f"Результат: {reader2}")
print(f"Ожидание: id=2")
print()


# print("=== Тест 5: зарегистрировать дубль email ===")
# dup = service.register(
#     name="Другой Иван",
#     email="ivan@example.com",
#     phone="+7-900-999-99-99",
# )
# print(f"Результат: {dup}")
# print(f"Ожидание: None (email занят)")
# print()


print("=== Тест 6: регистрация с пустым именем ===")
try:
    bad = service.register(name="", email="test@example.com")
    print(f"Результат: {bad}")
    print(f"Ожидание: None или исключение")
except ValueError as e:
    print(f"Исключение: {e}")
    print(f"Ожидание: обработано")
print()

#
# print("=== Тест 7: регистрация с невалидным email ===")
# bad = service.register(name="Тест", email="без-собаки")
# print(f"Результат: {bad}")
# print(f"Ожидание: None (если валидация есть)")
# print()


print("=== Тест 8: получить по email ===")
found = service.get_by_email("ivan@example.com")
print(f"Результат: {found}")
print(f"Ожидание: Иван Иванов")
print()


print("=== Тест 9: получить по email (регистр) ===")
found = service.get_by_email("IVAN@EXAMPLE.COM")
print(f"Результат: {found}")
print(f"Ожидание: тот же читатель (регистр не важен)")
print()


print("=== Тест 10: получить по email — несуществующий ===")
found = service.get_by_email("нет@example.com")
print(f"Результат: {found}")
print(f"Ожидание: None")
print()


print("=== Тест 11: получить по email — пустая строка ===")
found = service.get_by_email("")
print(f"Результат: {found}")
print(f"Ожидание: None (не падает)")
print()


print("=== Тест 12: список всех ===")
readers = service.list_all()
print(f"Найдено: {len(readers)}")
print(f"Ожидание: 2")
print()


print("=== Тест 13: поиск по имени ===")
results = service.search("иван")
print(f"Найдено: {len(results)}")
print(f"Ожидание: 1")
print()


print("=== Тест 14: поиск по email ===")
results = service.search("maria")
print(f"Найдено: {len(results)}")
print(f"Ожидание: 1 (Мария)")
print()


print("=== Тест 15: поиск с пустым словом ===")
try:
    results = service.search(None)
    print(f"Результат: {results}")
    print(f"Ожидание: [] (без падения)")
except Exception as e:
    print(f"УПАЛО: {e}")
    print(f"Ожидание: [] без падения")
print()


print("=== Тест 16: найти по имени ===")
results = service.find_by_name("Мария Петрова")
print(f"Найдено: {len(results)}")
print(f"Ожидание: 1")
print()


print("=== Тест 17: обновить читателя ===")
result = service.update(1, phone="+7-900-000-00-00")
print(f"Результат: {result}")
print(f"Ожидание: True")
reader = service.get(1)
print(f"phone: {reader.phone}")
print(f"Ожидание: '+7-900-000-00-00'")
print()


print("=== Тест 18: обновить email на существующий ===")
result = service.update(1, email="maria@example.com")
print(f"Результат: {result}")
print(f"Ожидание: False (email занят)")
print()


print("=== Тест 19: обновить с пустым именем ===")
result = service.update(1, name="   ")
print(f"Результат: {result}")
print(f"Ожидание: False")
print()


print("=== Тест 20: удалить ===")
result = service.delete(2)
print(f"Результат: {result}")
print(f"Ожидание: True")
print(f"Всего читателей: {len(service.list_all())}")
print(f"Ожидание: 1")
print()


print("=== Тест 21: удалить несуществующего ===")
result = service.delete(999)
print(f"Результат: {result}")
print(f"Ожидание: False")
print()


print("=== Тест 22: удалить с None ===")
result = service.delete(None)
print(f"Результат: {result}")
print(f"Ожидание: False (без падения)")
print()


print("=== Всё. Проверь вывод ===")