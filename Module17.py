        # ex. 17.1.1.
# squares = [n ** 2 for n in range(1, 11)]
# print(squares)

        # ex. 17.1.2.
# celsius = [0, 20, 37, 100]
# fahrenheit = [round(c * 9 / 5 + 32, 1) for c in celsius]
# print(fahrenheit)

        # ex. 17.1.3.
# cities = ["Київ", "Ужгород", "Львів", "Чернігів", "Суми"]
# print([c for c in cities if len(c) > 5])

        # ex. 17.1.4.
# goods = {"ноутбук": 32000, "мишка": 450, "монітор": 7800, "кабель": 120}
# sale = {name: round(price * 0.85) for name, price in goods.items() if price > 1000}
# print(sale)

        # ex. 17.1.5.
# names = ["Оля", "Олег", "Іра", "Ігор", "Тарас"]
# print(sorted({name[0] for name in names}))

        # ex. 17.1.6.
# result = ["парне" if n % 2 == 0 else n for n in range(1, 7)]
# print(result)

        # ex. 17.2.1.
# grades = [[10, 12], [8, 9, 11], [12]]
# flat = [g for subject in grades for g in subject]
# print(flat)

        # ex. 17.2.2.
# cart = {"хліб": (32, 2), "сир": (145, 1), "молоко": (42, 3)}
# total = sum(price * qty for price, qty in cart.values())
# print("Разом:", total, "грн")

        # ex. 17.2.3.
# cells = [(row, col) for row in range(2) for col in range(3)]
# print(cells)

        # ex. 17.2.4.
# sentence = "Я люблю пити каву з молоком зранку"
# print(sum(1 for w in sentence.split() if len(w) > 3))

        # ex. 17.2.5.
# matrix = [[1, 2, 3], [4, 5, 6]]
# transposed = [[row[i] for row in matrix] for i in range(len(matrix[0]))]
# print(transposed)

        # ex. 17.2.6.
# g = (n for n in range(3))
# print(sum(g))  # 3
# print(sum(g))  # 0 — генератор уже вичерпано

        # ex. 17.3.1.
# for i, item in enumerate(["молоко", "яйця", "хліб"], start=1):
#     print(f"{i}) {item}")

        # ex. 17.3.2.
# names = ["Оля", "Тарас"]
# phones = ["093-111-22-33", "067-444-55-66"]
# for name, phone in zip(names, phones):
#     print(f"{name}: {phone}")

        # ex. 17.3.3.
# days = ["пн", "вт", "ср", "чт"]
# temps = [7, 11, 9, 5]
# d = dict(zip(days, temps))
# print(d)
# print("Найтепліший день:", max(d, key=d.get))

        # ex. 17.3.4.
# orders = [350, 1200, 80, 990]
# print(any(o > 1000 for o in orders))
# print(all(o > 50 for o in orders))

        # ex. 17.3.5.
# answers = ["a", "c", "b", "d"]
# correct = ["a", "b", "b", "d"]
# print("Правильних:", sum(a == c for a, c in zip(answers, correct)))

        # ex. 17.3.6.
# def valid_login(login):
#     return 3 <= len(login) <= 12 and all(ch.isascii() and ch.isalnum() for ch in login)
#
#
# print(valid_login("olia2026"))
# print(valid_login("оля!"))

        # ex. 17.4.1.
# words = ["кіт", "слон", "їжак", "бобер", "лис"]
# print(sorted(words, key=lambda w: (len(w), w)))

        # ex. 17.4.2.
# items = [("олівець", 15), ("зошит", 32), ("ручка", 25)]
# print(max(items, key=lambda item: item[1])[0])

        # ex. 17.4.3.
# queue = ["Оля", "Петро", "Іра", "Макс"]
# first, *waiting = queue
# print(first)
# print(waiting)

        # ex. 17.4.4.
# day, month, year = "12.11.2026".split(".")
# *_, year = "12.11.2026".split(".")
# print(year)

        # ex. 17.4.5.
# merged = [*["Оля", "Іра"], "Макс", *["Тарас"]]
# print(merged)

        # ex. 17.4.6.
# rows = ["Оля 7 9 10", "Петро 5 8"]
# for row in rows:
#     name, *scores = row.split()
#     print(name, sum(int(s) for s in scores))

        # ex. 17.5.1.
# def evens(limit):
#     for n in range(0, limit + 1, 2):
#         yield n
#
#
# print(list(evens(10)))

        # ex. 17.5.2.
# def repeat_word(word, times):
#     for _ in range(times):
#         yield word
#
#
# for w in repeat_word("Слава", 3):
#     print(w)

        # ex. 17.5.3.
# def week():
#     for day in ["понеділок", "вівторок", "середа", "четвер", "п'ятниця", "субота", "неділя"]:
#         yield day
#
#
# days = week()
# print(next(days))
# print(next(days))

        # ex. 17.5.4.
# def prices_with_vat(prices):
#     for p in prices:
#         yield round(p * 1.2, 2)
#
#
# print(sum(prices_with_vat([100, 49.99, 250])))

        # ex. 17.5.5.
# def chunks(items, size):
#     for i in range(0, len(items), size):
#         yield items[i:i + size]
#
#
# print(list(chunks([1, 2, 3, 4, 5], 2)))

        # ex. 17.5.6.
# with open("log.txt", "w", encoding="utf-8") as f:
#     f.write("OK вхід\nERROR диск\nOK вихід\nERROR мережа\n")
#
#
# def errors(path):
#     with open(path, encoding="utf-8") as f:
#         for line in f:
#             if line.startswith("ERROR"):
#                 yield line.rstrip("\n")
#
#
# for line in errors("log.txt"):
#     print(line)

        # ex. 17.6.1.
# with open("plan.txt", "w", encoding="utf-8") as f:
#     f.write("сніданок\nнавчання\nспорт\n")
#
# with open("plan.txt", encoding="utf-8") as f:
#     lines = f.readlines()
# print("Рядків:", len(lines))

        # ex. 17.6.2.
# with open("test.txt", "w", encoding="utf-8") as f:
#     print(f.closed)  # False
# print(f.closed)      # True

        # ex. 17.6.3.
# class Greeting:
#     def __enter__(self):
#         print("Привіт!")
#         return self
#
#     def __exit__(self, exc_type, exc, tb):
#         print("Бувай!")
#
#
# with Greeting():
#     print("Як справи?")

        # ex. 17.6.4.
# with open("names.txt", "w", encoding="utf-8") as f:
#     f.write("оля\nтарас\n")
#
# with open("names.txt", encoding="utf-8") as src, open("names_title.txt", "w", encoding="utf-8") as dst:
#     for line in src:
#         dst.write(line.strip().capitalize() + "\n")
#
# with open("names_title.txt", encoding="utf-8") as f:
#     print(f.read())

        # ex. 17.6.5.
# class Banner:
#     def __init__(self, width):
#         self.width = width
#
#     def __enter__(self):
#         print("*" * self.width)
#         return self
#
#     def __exit__(self, exc_type, exc, tb):
#         print("*" * self.width)
#
#
# with Banner(12):
#     print("Розпродаж!")

        # ex. 17.6.6.
# from contextlib import contextmanager
#
#
# @contextmanager
# def banner(width):
#     print("*" * width)
#     yield
#     print("*" * width)
#
#
# with banner(12):
#     print("Розпродаж!")

        # ex. 17.7.1.
# def stars(func):
#     def wrapper():
#         print("***")
#         func()
#         print("***")
#     return wrapper
#
#
# @stars
# def news():
#     print("Новини дня")
#
#
# news()

        # ex. 17.7.2.
# def twice(func):
#     def wrapper():
#         func()
#         func()
#     return wrapper
#
#
# @twice
# def cheer():
#     print("Гол!")
#
#
# cheer()

        # ex. 17.7.3.
# def uppercase(func):
#     def wrapper(*args, **kwargs):
#         return func(*args, **kwargs).upper()
#     return wrapper
#
#
# @uppercase
# def greet(name):
#     return f"привіт, {name}"
#
#
# print(greet("Оля"))

        # ex. 17.7.4.
# def announce(func):
#     def wrapper(*args, **kwargs):
#         print("Запускаю", func.__name__)
#         return func(*args, **kwargs)
#     return wrapper
#
#
# @announce
# def area(w, h):
#     return w * h
#
#
# print(area(3, 4))

        # ex. 17.7.5.
# from functools import wraps
#
#
# def announce(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         print("Запускаю", func.__name__)
#         return func(*args, **kwargs)
#     return wrapper
#
#
# @announce
# def area(w, h):
#     """Повертає площу прямокутника."""
#     return w * h
#
#
# print(area.__name__)
# print(area.__doc__)

        # ex. 17.7.6.
# def positive_only(func):
#     def wrapper(*args):
#         if any(a < 0 for a in args):
#             print("Помилка: від'ємні числа")
#             return None
#         return func(*args)
#     return wrapper
#
#
# @positive_only
# def add(a, b):
#     return a + b
#
#
# print(add(2, 3))
# print(add(2, -3))

        # ex. 17.8.1.
# def triangle_area(base, height):
#     return base * height / 2
#
#
# print(triangle_area(6, 4))

        # ex. 17.8.2.
# subjects = ["математика", "історія"]
# marks = [11, 9]
# for subject, mark in zip(subjects, marks):
#     print(f"{subject}: {mark}")

        # ex. 17.8.3.
# day = "нд"
# if day in ("сб", "нд"):
#     print("Вихідний")

        # ex. 17.8.4.
# result = [w.upper() for w in ["кіт", "слон", "миша"] if len(w) > 3]
# print(result)

        # ex. 17.8.5.
# ORDER_SUM = 500
# FREE_DELIVERY_FROM = 1000
# DELIVERY_RATE = 0.05
#
# delivery = ORDER_SUM * DELIVERY_RATE if ORDER_SUM < FREE_DELIVERY_FROM else 0
# print(f"Доставка: {delivery} грн")

        # ex. 17.8.6.
# def grade_word(g):
#     if g >= 10:
#         return "високий"
#     if g >= 7:
#         return "достатній"
#     return "початковий"
#
#
# for g in (11, 8, 3):
#     print(grade_word(g))
