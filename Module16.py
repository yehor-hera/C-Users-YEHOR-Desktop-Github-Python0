        # ex. 16.1.1.
# class Person:
#     def __init__(self, name):
#         self.name = name
#
#     def greet(self):
#         print(f"Привіт, я {self.name}")
#
#
# class Student(Person):
#     def study(self, subject):
#         print(f"{self.name} вчить {subject}")
#
#
# s = Student("Оля")
# s.greet()
# s.study("математику")

        # ex. 16.1.2.
# class Device:
#     def __init__(self, name):
#         self.name = name
#
#     def turn_on(self):
#         print(f"{self.name} увімкнено")
#
#
# class Phone(Device):
#     def call(self, number):
#         print(f"Дзвоню на {number}")
#
#
# class Laptop(Device):
#     def code(self):
#         print("Пишу код")
#
#
# phone = Phone("Телефон")
# laptop = Laptop("Ноутбук")
# phone.turn_on()
# phone.call("050-111-22-33")
# laptop.turn_on()
# laptop.code()

        # ex. 16.1.3.
# class A:
#     sound = "а-а"
#
#     def hello(self):
#         print("Привіт від A:", self.sound)
#
#
# class B(A):
#     sound = "бе-бе"
#
#
# A().hello()  # Привіт від A: а-а
# B().hello()  # Привіт від A: бе-бе (метод успадковано, а sound — з B)

        # ex. 16.1.4.
# class WrongAge(Exception):
#     pass
#
#
# def check_age(age):
#     if not 0 <= age <= 120:
#         raise WrongAge(f"Неможливий вік: {age}")
#     return age
#
#
# for age in (25, -3, 200):
#     try:
#         print(check_age(age))
#     except WrongAge as e:
#         print(e)

        # ex. 16.2.1.
# class Animal:
#     def __init__(self, name):
#         self.name = name
#
#     def speak(self):
#         print(f"{self.name} видає звук")
#
#
# class Bird(Animal):
#     def speak(self):
#         print(f"{self.name}: Цвірінь!")
#
#
# Animal("Тварина").speak()
# Bird("Кеша").speak()

        # ex. 16.2.2.
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#
# class Student(Person):
#     def __init__(self, name, age, grade):
#         super().__init__(name, age)
#         self.grade = grade
#
#
# s = Student("Оля", 15, 9)
# print(f"{s.name}, {s.age} р., {s.grade} клас")

        # ex. 16.2.3.
# class Person:
#     def __init__(self, name):
#         self.name = name
#
#     def info(self):
#         return f"Ім'я: {self.name}"
#
#
# class Teacher(Person):
#     def __init__(self, name, subject):
#         super().__init__(name)
#         self.subject = subject
#
#     def info(self):
#         return super().info() + f", предмет: {self.subject}"
#
#
# print(Teacher("Ірина", "історія").info())

        # ex. 16.2.4.
# class Pet:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#
# class Cat(Pet):
#     def __init__(self, name, age, color):
#         super().__init__(name, age)  # без цього name і age не створюються
#         self.color = color
#
#
# c = Cat("Мурка", 2, "сіра")
# print(c.name, c.age, c.color)

        # ex. 16.2.5.
# class Customer:
#     def price(self, amount):
#         return amount
#
#
# class VipCustomer(Customer):
#     def price(self, amount):
#         return super().price(amount) * 0.85
#
#
# print(Customer().price(1000))
# print(VipCustomer().price(1000))

        # ex. 16.3.1.
# class Cat:
#     def speak(self):
#         return "Мяу"
#
#
# class Dog:
#     def speak(self):
#         return "Гав"
#
#
# class Cow:
#     def speak(self):
#         return "Му"
#
#
# for animal in [Cat(), Dog(), Cow()]:
#     print(animal.speak())

        # ex. 16.3.2.
# class CashPayment:
#     def pay(self, amount):
#         print(f"Готівкою: {amount} грн")
#
#
# class CardPayment:
#     def pay(self, amount):
#         print(f"Карткою: {amount} грн (комісія {amount * 0.01} грн)")
#
#
# for method in [CashPayment(), CardPayment()]:
#     method.pay(250)

        # ex. 16.3.3.
# class Vehicle:
#     pass
#
#
# class Car(Vehicle):
#     pass
#
#
# car = Car()
# print(isinstance(car, Car))      # True
# print(isinstance(car, Vehicle))  # True
# print(isinstance(car, str))      # False
# print(isinstance("car", str))    # True

        # ex. 16.3.4.
# def count_types(items):
#     strings = numbers = other = 0
#     for item in items:
#         if isinstance(item, str):
#             strings += 1
#         elif isinstance(item, (int, float)) and not isinstance(item, bool):
#             numbers += 1
#         else:
#             other += 1
#     return strings, numbers, other
#
#
# s, n, o = count_types([1, "a", 2.5, None, "b", True, [3]])
# print(f"рядків: {s}, чисел: {n}, інше: {o}")

        # ex. 16.3.5.
# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary
#
#     def bonus(self):
#         return self.salary * 0.1
#
#
# class Manager(Employee):
#     def bonus(self):
#         return super().bonus() + 2000
#
#
# staff = [Employee("Оля", 20000), Employee("Тарас", 30000), Manager("Іра", 40000)]
# print("Усього бонусів:", sum(e.bonus() for e in staff))

        # ex. 16.4.1.
# import math
#
#
# class Circle:
#     def __init__(self, radius):
#         self.radius = radius
#
#     @property
#     def diameter(self):
#         return self.radius * 2
#
#     @property
#     def area(self):
#         return round(math.pi * self.radius ** 2, 2)
#
#
# c = Circle(2)
# print(c.diameter, c.area)

        # ex. 16.4.2.
# class Person:
#     def __init__(self, first, last):
#         self.first = first
#         self.last = last
#
#     @property
#     def full_name(self):
#         return f"{self.first} {self.last}"
#
#
# p = Person("Тарас", "Шевченко")
# print(p.full_name)
# p.first = "Леся"
# p.last = "Українка"
# print(p.full_name)

        # ex. 16.4.3.
# class Product:
#     def __init__(self, price):
#         self.price = price
#
#     @property
#     def price(self):
#         return self._price
#
#     @price.setter
#     def price(self, value):
#         if value <= 0:
#             raise ValueError("Ціна має бути більшою за 0")
#         self._price = value
#
#
# p = Product(10)
# for new_price in (50, -10):
#     try:
#         p.price = new_price
#         print("Ціна:", p.price)
#     except ValueError as e:
#         print("Помилка:", e)

        # ex. 16.4.4.
# class Temperature:
#     def __init__(self, celsius):
#         self.celsius = celsius
#
#     @property
#     def celsius(self):
#         return self._celsius
#
#     @celsius.setter
#     def celsius(self, value):
#         if value < -273.15:
#             raise ValueError("Нижче абсолютного нуля")
#         self._celsius = value
#
#     @property
#     def fahrenheit(self):
#         return self._celsius * 9 / 5 + 32
#
#
# t = Temperature(0)
# t.celsius = 25
# print(t.celsius, t.fahrenheit)
# try:
#     t.celsius = -300
# except ValueError as e:
#     print("Помилка:", e)

        # ex. 16.4.5.
# class BankAccount:
#     def __init__(self, balance=0):
#         self._balance = balance
#
#     @property
#     def balance(self):
#         return self._balance
#
#     def deposit(self, amount):
#         self._balance += amount
#
#     def withdraw(self, amount):
#         if amount > self._balance:
#             raise ValueError("Не вистачає грошей")
#         self._balance -= amount
#
#
# acc = BankAccount()
# acc.deposit(500)
# acc.withdraw(200)
# print(acc.balance)
# try:
#     acc.balance = 10 ** 6
# except AttributeError:
#     print("balance лише для читання")
# try:
#     acc.withdraw(1000)
# except ValueError as e:
#     print(e)

        # ex. 16.5.1.
# class Book:
#     def __init__(self, title):
#         self.title = title
#
#     def __repr__(self):
#         return f"Book({self.title!r})"
#
#
# print([Book("Кобзар"), Book("Енеїда")])

        # ex. 16.5.2.
# class Money:
#     def __init__(self, amount, currency):
#         self.amount = amount
#         self.currency = currency
#
#     def __eq__(self, other):
#         return self.amount == other.amount and self.currency == other.currency
#
#
# print(Money(100, "грн") == Money(100, "грн"))
# print(Money(100, "грн") == Money(100, "USD"))
# print(Money(100, "грн") == Money(50, "грн"))

        # ex. 16.5.3.
# class Product:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#
#     def __lt__(self, other):
#         return self.price < other.price
#
#
# items = [Product("Сир", 180), Product("Хліб", 30), Product("Молоко", 45)]
# print([p.name for p in sorted(items)])
# print(max(items).name)

        # ex. 16.5.4.
# class Time:
#     def __init__(self, hours, minutes):
#         self.hours = hours
#         self.minutes = minutes
#
#     def __repr__(self):
#         return f"{self.hours:02d}:{self.minutes:02d}"
#
#     def __eq__(self, other):
#         return (self.hours, self.minutes) == (other.hours, other.minutes)
#
#     def __lt__(self, other):
#         return (self.hours, self.minutes) < (other.hours, other.minutes)
#
#
# schedule = [Time(14, 30), Time(9, 5), Time(11, 0)]
# print(sorted(schedule))
# print(Time(9, 5) in schedule)

        # ex. 16.6.1.
# class Library:
#     def __init__(self, books):
#         self.books = books
#
#     def __len__(self):
#         return len(self.books)
#
#
# lib = Library(["Кобзар", "Енеїда", "Лісова пісня"])
# print(f"У бібліотеці {len(lib)} книжки")

        # ex. 16.6.2.
# class ShoppingList:
#     def __init__(self):
#         self.items = []
#
#     def add(self, item):
#         self.items.append(item)
#
#     def __contains__(self, item):
#         return item in self.items
#
#
# shopping = ShoppingList()
# shopping.add("молоко")
# shopping.add("яйця")
# print("яйця" in shopping)
# print("борошно" in shopping)

        # ex. 16.6.3.
# class Distance:
#     def __init__(self, km):
#         self.km = km
#
#     def __add__(self, other):
#         return Distance(self.km + other.km)
#
#     def __str__(self):
#         return f"{self.km} км"
#
#
# total = Distance(3.5) + Distance(7) + Distance(2)
# print(total)

        # ex. 16.6.4.
# class Vector:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
#
#     def __add__(self, other):
#         return Vector(self.x + other.x, self.y + other.y)
#
#     def __eq__(self, other):
#         return self.x == other.x and self.y == other.y
#
#     def __repr__(self):
#         return f"Vector({self.x}, {self.y})"
#
#
# result = Vector(1, 2) + Vector(3, 4)
# print(result == Vector(4, 6))
# print(result)

        # ex. 16.6.5.
# class Team:
#     def __init__(self, name, players):
#         self.name = name
#         self.players = players
#
#     def __len__(self):
#         return len(self.players)
#
#     def __contains__(self, player):
#         return player in self.players
#
#     def __add__(self, other):
#         return Team(f"{self.name} + {other.name}", self.players + other.players)
#
#
# a = Team("A", ["Оля", "Тарас"])
# b = Team("B", ["Іра", "Макс", "Ніна"])
# both = a + b
# print(both.name, len(both))
# print("Іра" in both)

        # ex. 16.7.1.
# class Point:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
#
#     @classmethod
#     def from_string(cls, text):
#         x, y = text.split(",")
#         return cls(int(x), int(y))
#
#
# p = Point.from_string("3,4")
# print(p.x, p.y)

        # ex. 16.7.2.
# class Product:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#
#     @classmethod
#     def from_dict(cls, d):
#         return cls(d["name"], d["price"])
#
#
# p = Product.from_dict({"name": "Чай", "price": 89})
# print(p.name, p.price)

        # ex. 16.7.3.
# class Converter:
#     @staticmethod
#     def km_to_miles(km):
#         return round(km * 0.621371, 2)
#
#     @staticmethod
#     def kg_to_lb(kg):
#         return round(kg * 2.20462, 2)
#
#
# print(Converter.km_to_miles(42.195))
# print(Converter.kg_to_lb(70))

        # ex. 16.7.4.
# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
#
#     def area(self):
#         return self.width * self.height
#
#     @classmethod
#     def square(cls, side):
#         return cls(side, side)
#
#
# print(Rectangle.square(6).area())
# print(Rectangle(3, 4).area())

        # ex. 16.7.5.
# class Grade:
#     def __init__(self, subject, score):
#         self.subject = subject
#         self.score = score
#
#     @staticmethod
#     def is_valid(score):
#         return 1 <= score <= 12
#
#     @classmethod
#     def from_string(cls, text):
#         subject, score = text.split(":")
#         score = int(score)
#         if not cls.is_valid(score):
#             raise ValueError(f"Неможливий бал: {score}")
#         return cls(subject, score)
#
#
# for line in ["Математика:11", "Фізика:15"]:
#     try:
#         g = Grade.from_string(line)
#         print(g.subject, g.score)
#     except ValueError as e:
#         print("Помилка:", e)

        # ex. 16.8.1.
# from dataclasses import dataclass
#
#
# @dataclass
# class Book:
#     title: str
#     author: str
#     year: int
#
#
# print(Book("Кобзар", "Шевченко", 1840))

        # ex. 16.8.2.
# from dataclasses import dataclass
#
#
# @dataclass
# class Item:
#     name: str
#     price: float
#     qty: int = 1
#
#     def total(self):
#         return self.price * self.qty
#
#
# print(Item("зошит", 25).total(), Item("ручка", 18, 4).total())

        # ex. 16.8.3.
# from dataclasses import dataclass
#
#
# @dataclass
# class Color:
#     r: int
#     g: int
#     b: int
#
#
# print(Color(255, 0, 0) == Color(255, 0, 0))
# print(Color(255, 0, 0) == Color(0, 0, 255))

        # ex. 16.8.4.
# from dataclasses import dataclass, field
#
#
# @dataclass
# class Student:
#     name: str
#     grades: list = field(default_factory=list)
#
#     def add(self, grade):
#         self.grades.append(grade)
#
#     def average(self):
#         return sum(self.grades) / len(self.grades)
#
#
# s = Student("Оля")
# s.add(9)
# s.add(11)
# s.add(10)
# print(s)
# print(s.average())

        # ex. 16.8.5.
# from dataclasses import dataclass
#
#
# @dataclass(order=True)
# class Score:
#     points: int
#     player: str
#
#
# scores = [Score(120, "Оля"), Score(300, "Тарас"), Score(250, "Іра")]
# for i, s in enumerate(sorted(scores, reverse=True), start=1):
#     print(f"{i}. {s.player} — {s.points}")
