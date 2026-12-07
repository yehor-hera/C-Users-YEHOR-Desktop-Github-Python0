        # ex. 11.1.1.
# def multiply(*nums):
#     result = 1
#     for n in nums:
#         result *= n
#     return result
#
#
# print(multiply(2, 3, 4))
# print(multiply())

        # ex. 11.1.2.
# def count_args(*args):
#     return len(args)
#
#
# print(count_args("a", 1, True))

        # ex. 11.1.3.
# def shopping_list(*items):
#     for i, item in enumerate(items, start=1):
#         print(f"{i}. {item}")
#
#
# shopping_list("хліб", "молоко", "яйця")

        # ex. 11.1.4.
# def max_temp(city, *temps):
#     print(f"{city}: максимум {max(temps)}")
#
#
# max_temp("Київ", 3, 7, -1, 5)

        # ex. 11.1.5.
# def join_words(*words, sep=" "):
#     return sep.join(words)
#
#
# print(join_words("я", "люблю", "Python"))
# print(join_words("2026", "11", "12", sep="-"))

        # ex. 11.2.1.
# def print_settings(**settings):
#     for key, value in settings.items():
#         print(f"{key} = {value}")
#
#
# print_settings(theme="темна", font=14)

        # ex. 11.2.2.
# def rect_area(w, h):
#     return w * h
#
#
# sizes = [4, 6]
# print(rect_area(*sizes))

        # ex. 11.2.3.
# def greet(name, greeting):
#     print(f"{greeting}, {name}!")
#
#
# data = {"name": "Оля", "greeting": "Добрий вечір"}
# greet(**data)

        # ex. 11.2.4.
# def student_card(name, **grades):
#     avg = sum(grades.values()) / len(grades)
#     print(f"{name}: середній бал {avg}")
#
#
# student_card("Іра", math=11, history=9, english=10)

        # ex. 11.2.5.
# def build_url(base, **params):
#     query = "&".join(f"{k}={v}" for k, v in params.items())
#     return f"{base}?{query}"
#
#
# print(build_url("site.ua/search", q="python", page=2))

        # ex. 11.3.1.
# name = "Глобальна"
#
#
# def f():
#     name = "Локальна"
#     print(name)
#
#
# f()
# print(name)
# # Виведе: Локальна, потім Глобальна

        # ex. 11.3.2.
# my_list = [1, 2, 3]  # не називаємо змінну list, щоб не затінити вбудовану функцію
# print(list("abc"))

        # ex. 11.3.3.
# score = 0
#
#
# def add_points(points):
#     global score
#     score += points
#
#
# add_points(10)
# add_points(25)
# add_points(5)
# print("Рахунок:", score)

        # ex. 11.3.4.
# def add_points(score, points):
#     return score + points
#
#
# score = 0
# score = add_points(score, 10)
# score = add_points(score, 25)
# score = add_points(score, 5)
# print("Рахунок:", score)

        # ex. 11.3.5.
# def bank():
#     balance = 0
#
#     def deposit(amount):
#         nonlocal balance
#         balance += amount
#
#     deposit(100)
#     deposit(250)
#     print("Баланс:", balance)
#
#
# bank()

        # ex. 11.4.1.
# def greet(name):
#     print(f"Привіт, {name}!")
#
#
# hello = greet
# hello("Оля")

        # ex. 11.4.2.
# triple = lambda x: x * 3
# print(triple(5))

        # ex. 11.4.3.
# area = lambda w, h: w * h
# print(area(3, 4))

        # ex. 11.4.4.
# def apply_twice(func, x):
#     return func(func(x))
#
#
# print(apply_twice(lambda x: x + 10, 5))
# print(apply_twice(lambda x: x * 2, 3))

        # ex. 11.4.5.
# converters = {
#     "км → м": lambda x: x * 1000,
#     "год → хв": lambda x: x * 60,
# }
# for name, func in converters.items():
#     print(f"{name}: {func(3)}")

        # ex. 11.5.1.
# words = ["яблуко", "кіт", "груша", "ок"]
# print(sorted(words, key=len))

        # ex. 11.5.2.
# cities = ["Київ", "Дніпро", "Запоріжжя", "Львів"]
# print(max(cities, key=len))

        # ex. 11.5.3.
# squares = list(map(lambda x: x ** 2, [1, 2, 3, 4]))
# print(squares)

        # ex. 11.5.4.
# words = ["кава", "чай", "какао", "сік"]
# print(list(filter(lambda w: w.startswith("к"), words)))

        # ex. 11.5.5.
# prices = {"хліб": 28, "сир": 120, "молоко": 42}
# for name, price in sorted(prices.items(), key=lambda item: item[1]):
#     print(f"{name} — {price} грн")

        # ex. 11.5.6.
# people = [("Оля", 17), ("Тарас", 19), ("Іра", 18), ("Макс", 16)]
# adults = sorted(filter(lambda p: p[1] >= 18, people), key=lambda p: p[1])
# print([name for name, age in adults])

        # ex. 11.6.1.
# def sum_to(n):
#     if n == 1:
#         return 1
#     return n + sum_to(n - 1)
#
#
# print(sum_to(100))

        # ex. 11.6.2.
# def count_digits(n):
#     if n < 10:
#         return 1
#     return 1 + count_digits(n // 10)
#
#
# print(count_digits(2026))

        # ex. 11.6.3.
# def power(base, exp):
#     if exp == 0:
#         return 1
#     return base * power(base, exp - 1)
#
#
# print(power(2, 10))
# print(power(5, 0))

        # ex. 11.6.4.
# def fib(n):
#     if n < 2:
#         return n
#     return fib(n - 1) + fib(n - 2)
#
#
# print([fib(i) for i in range(10)])

        # ex. 11.6.5.
# def is_palindrome(word):
#     if len(word) < 2:
#         return True
#     if word[0] != word[-1]:
#         return False
#     return is_palindrome(word[1:-1])
#
#
# for w in ("казак", "мама", "радар"):
#     print(w, is_palindrome(w))

        # ex. 11.7.1.
# def area(w: float, h: float) -> float:
#     return w * h
#
#
# print(area(2.5, 4))

        # ex. 11.7.2.
# def is_even(n: int) -> bool:
#     return n % 2 == 0
#
#
# print(is_even(8))
# print(is_even(3))

        # ex. 11.7.3.
# def initials(full_name: str) -> str:
#     first, last = full_name.split()
#     return f"{first[0]}. {last[0]}."
#
#
# print(initials("Тарас Шевченко"))

        # ex. 11.7.4.
# def count_words(text: str) -> dict[str, int]:
#     counts = {}
#     for word in text.split():
#         counts[word] = counts.get(word, 0) + 1
#     return counts
#
#
# print(count_words("кіт пес кіт"))

        # ex. 11.7.5.
# def safe_divide(a: float, b: float) -> float | None:
#     if b == 0:
#         return None
#     return a / b
#
#
# print(safe_divide(10, 4))
# print(safe_divide(1, 0))

        # ex. 11.8.1.
# def add_grade(grade, grades=None):
#     if grades is None:
#         grades = []
#     grades.append(grade)
#     return grades
#
#
# print(add_grade(10))
# print(add_grade(12))

        # ex. 11.8.2.
# def add_contact(name, phone, book=None):
#     if book is None:
#         book = {}
#     book[name] = phone
#     return book
#
#
# print(add_contact("Оля", "050-111-22-33"))
# print(add_contact("Тарас", "067-444-55-66"))

        # ex. 11.8.3.
# def visit(city, route=[]):
#     route.append(city)
#     return len(route)
#
#
# print(visit("Київ"))       # 1
# print(visit("Львів"))      # 2 (список за замовчуванням спільний)
# print(visit("Одеса", []))  # 1 (новий список)
# print(visit("Харків"))     # 3

        # ex. 11.8.4.
# def new_playlist(name, songs=None):
#     if songs is None:
#         songs = []
#     return {"name": name, "songs": songs}
#
#
# first = new_playlist("Ранок")
# second = new_playlist("Вечір")
# first["songs"].append("Пісня 1")
# print(first)
# print(second)
