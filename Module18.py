        # ex. 18.2.1.
# bill = float(input("Сума рахунку: "))
# print(f"Рахунок: {bill:.2f} грн")

        # ex. 18.2.2.
# bill = float(input("Сума рахунку: "))
# percent = float(input("Відсоток чайових: "))
# tip = bill * percent / 100
# print(f"Чайові: {tip:.2f} грн")

        # ex. 18.2.3.
# bill = float(input("Сума рахунку: "))
# percent = float(input("Відсоток чайових: "))
# people = int(input("Кількість людей: "))
# total = bill * (1 + percent / 100)
# print(f"З кожного: {total / people:.2f} грн")

        # ex. 18.2.4.
# import math
#
# share = 343.75
# print(math.ceil(share))

        # ex. 18.3.1.
# secret = 42
# guess = int(input("Вгадай число: "))
# if guess == secret:
#     print("Вгадав!")
# else:
#     print("Не вгадав")

        # ex. 18.3.2.
# secret = 42
# guess = int(input("Вгадай число: "))
# if guess < secret:
#     print("Більше!")
# elif guess > secret:
#     print("Менше!")
# else:
#     print("Вгадав!")

        # ex. 18.3.3.
# secret = 42
# attempts = 0
# while True:
#     guess = int(input("Вгадай число: "))
#     attempts += 1
#     if guess < secret:
#         print("Більше!")
#     elif guess > secret:
#         print("Менше!")
#     else:
#         print(f"Вгадав за {attempts} спроб!")
#         break

        # ex. 18.3.4.
# secret = 42
# for attempt in range(1, 6):
#     guess = int(input(f"Спроба {attempt}/5: "))
#     if guess == secret:
#         print(f"Вгадав за {attempt} спроб!")
#         break
#     print("Більше!" if guess < secret else "Менше!")
# else:
#     print(f"Програв! Число було {secret}")

        # ex. 18.4.1.
# todos = []
# todos.append("Зробити домашнє завдання")
# todos.append("Купити хліб")
# for i, todo in enumerate(todos, start=1):
#     print(f"{i}. {todo}")

        # ex. 18.4.2.
# todos = []
# while True:
#     command = input("2 — додати справу, 0 — вийти: ")
#     if command == "2":
#         todos.append(input("Нова справа: "))
#     elif command == "0":
#         break
# print(todos)

        # ex. 18.4.3.
# todos = ["Зробити домашнє завдання", "Купити хліб", "Прибрати"]
# number = int(input("Номер справи для видалення: "))
# if 1 <= number <= len(todos):
#     removed = todos.pop(number - 1)
#     print("Видалено:", removed)
# else:
#     print("Такого номера немає")
# print(todos)

        # ex. 18.5.1.
# text = "Я люблю Python. Python класний!"
# print("Символів:", len(text))
# print("Слів:", len(text.split()))

        # ex. 18.5.2.
# text = "Я люблю Python. Python класний!"
# for mark in ".,!?":
#     text = text.replace(mark, "")
# text = text.lower()
# print(text)

        # ex. 18.5.3.
# text = "я люблю python python класний"
# counts = {}
# for word in text.split():
#     counts[word] = counts.get(word, 0) + 1
# print(counts)

        # ex. 18.5.4.
# counts = {"я": 1, "люблю": 1, "python": 2, "класний": 1}
# best = max(counts, key=counts.get)
# print(best, counts[best])

        # ex. 18.6.1.
# def average(marks):
#     return sum(marks) / len(marks)
#
#
# print(average([10, 11, 12, 9]))

        # ex. 18.6.2.
# def level(avg):
#     if avg >= 10:
#         return "високий"
#     if avg >= 7:
#         return "достатній"
#     if avg >= 4:
#         return "середній"
#     return "початковий"
#
#
# for avg in (10.5, 7.5, 3):
#     print(avg, level(avg))

        # ex. 18.6.3.
# def average(marks):
#     return sum(marks) / len(marks)
#
#
# students = {"Оля": [10, 11, 12], "Тарас": [7, 8, 9]}
# for name, marks in students.items():
#     print(f"{name}: {average(marks):.2f}")

        # ex. 18.6.4.
# def average(marks):
#     return sum(marks) / len(marks)
#
#
# students = {"Оля": [10, 11, 12], "Тарас": [7, 8, 9], "Іра": [11, 12, 12]}
# ranking = sorted(students.items(), key=lambda item: average(item[1]), reverse=True)
# for name, marks in ranking:
#     print(f"{name}: {average(marks):.2f}")

        # ex. 18.7.1.
# ALPHABET = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
# index = ALPHABET.index("в")
# print(index)
# print(ALPHABET[(index + 3) % len(ALPHABET)])

        # ex. 18.7.2.
# ALPHABET = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
#
#
# def shift_char(ch, shift):
#     index = ALPHABET.index(ch)
#     return ALPHABET[(index + shift) % len(ALPHABET)]
#
#
# print(shift_char("я", 2))

        # ex. 18.7.3.
# ALPHABET = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
#
#
# def shift_char(ch, shift):
#     return ALPHABET[(ALPHABET.index(ch) + shift) % len(ALPHABET)]
#
#
# def encrypt(text, shift):
#     return "".join(shift_char(ch, shift) if ch in ALPHABET else ch for ch in text)
#
#
# print(encrypt("кіт", 5))
# print(encrypt(encrypt("кіт", 5), -5))

        # ex. 18.8.1.
# import string
#
# print(string.ascii_lowercase)
# print(string.ascii_uppercase)
# print(string.digits)

        # ex. 18.8.2.
# import random
# import string
#
# random.seed(1)
# chars = string.ascii_lowercase + string.digits
# password = "".join(random.choice(chars) for _ in range(8))
# print(password)
# print("Довжина:", len(password))

        # ex. 18.8.3.
# def check(password):
#     has_lower = any(ch.islower() for ch in password)
#     has_upper = any(ch.isupper() for ch in password)
#     has_digit = any(ch.isdigit() for ch in password)
#     return has_lower and has_upper and has_digit
#
#
# for p in ("abc", "Abc1", "ABC123"):
#     print(p, check(p))

        # ex. 18.9.1.
# question = {
#     "q": "Яка столиця України?",
#     "options": ["Львів", "Київ", "Одеса"],
#     "answer": 2,
# }
# print(question["q"])
# for i, option in enumerate(question["options"], start=1):
#     print(f"{i}. {option}")

        # ex. 18.9.2.
# question = {
#     "q": "Яка столиця України?",
#     "options": ["Львів", "Київ", "Одеса"],
#     "answer": 2,
# }
# print(question["q"])
# for i, option in enumerate(question["options"], start=1):
#     print(f"{i}. {option}")
# choice = int(input("Твоя відповідь: "))
# if choice == question["answer"]:
#     print("Правильно!")
# else:
#     print("Правильна відповідь:", question["options"][question["answer"] - 1])

        # ex. 18.9.3.
# correct = 3
# total = 4
# print(f"{correct / total * 100:.0f}%")

        # ex. 18.10.1.
# import json
#
# contacts = {"Оля": "050-111-22-33", "Тарас": "067-444-55-66"}
# with open("contacts.json", "w", encoding="utf-8") as f:
#     json.dump(contacts, f, ensure_ascii=False, indent=2)
#
# with open("contacts.json", encoding="utf-8") as f:
#     print(f.read())

        # ex. 18.10.2.
# import json
#
#
# def load():
#     try:
#         with open("contacts.json", encoding="utf-8") as f:
#             return json.load(f)
#     except FileNotFoundError:
#         return {}
#
#
# print(load())

        # ex. 18.10.3.
# import json
#
#
# def load():
#     try:
#         with open("contacts.json", encoding="utf-8") as f:
#             return json.load(f)
#     except FileNotFoundError:
#         return {}
#
#
# def save(contacts):
#     with open("contacts.json", "w", encoding="utf-8") as f:
#         json.dump(contacts, f, ensure_ascii=False, indent=2)
#
#
# contacts = load()
# contacts["Іра"] = "093-777-88-99"
# save(contacts)
# print(load())

        # ex. 18.11.1.
# class Account:
#     def __init__(self, owner, balance=0):
#         self.owner = owner
#         self.balance = balance
#
#     def deposit(self, amount):
#         self.balance += amount
#
#
# acc = Account("Оля", 100)
# acc.deposit(200)
# print(acc.balance)

        # ex. 18.11.2.
# class Account:
#     def __init__(self, owner, balance=0):
#         self.owner = owner
#         self.balance = balance
#
#     def deposit(self, amount):
#         self.balance += amount
#
#     def withdraw(self, amount):
#         if amount > self.balance:
#             raise ValueError("Не вистачає грошей")
#         self.balance -= amount
#
#
# acc = Account("Оля", 100)
# try:
#     acc.withdraw(500)
# except ValueError as e:
#     print(e)

        # ex. 18.11.3.
# class Account:
#     def __init__(self, owner, balance=0):
#         self.owner = owner
#         self.balance = balance
#         self.history = []
#
#     def deposit(self, amount):
#         self.balance += amount
#         self.history.append(f"+{amount}")
#
#     def withdraw(self, amount):
#         if amount > self.balance:
#             raise ValueError("Не вистачає грошей")
#         self.balance -= amount
#         self.history.append(f"-{amount}")
#
#     def __str__(self):
#         return f"{self.owner}: {self.balance} грн"
#
#
# acc = Account("Оля", 100)
# print(acc)
# acc.deposit(50)
# acc.withdraw(30)
# print(acc)
# print(acc.history)

        # ex. 18.11.4.
# class Account:
#     def __init__(self, owner, balance=0):
#         self.owner = owner
#         self.balance = balance
#
#     def deposit(self, amount):
#         self.balance += amount
#
#     def withdraw(self, amount):
#         if amount > self.balance:
#             raise ValueError("Не вистачає грошей")
#         self.balance -= amount
#
#     def __str__(self):
#         return f"{self.owner}: {self.balance} грн"
#
#
# def transfer(source, target, amount):
#     try:
#         source.withdraw(amount)
#     except ValueError as e:
#         print("Переказ не виконано:", e)
#         return
#     target.deposit(amount)
#
#
# a = Account("Оля", 100)
# b = Account("Тарас", 50)
# transfer(a, b, 70)
# transfer(a, b, 500)
# print(a)
# print(b)
