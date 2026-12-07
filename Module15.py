        # ex. 15.1.1.
# class Book:
#     pass
#
#
# b = Book()
# print(type(b))

        # ex. 15.1.2.
# class Car:
#     pass
#
#
# my_car = Car()
# my_car.brand = "Toyota"
# my_car.year = 2020
# print(my_car.brand, my_car.year)

        # ex. 15.1.3.
# print(type(3.5))
# print(type(True))
# print(type(None))
# print(type((1, 2)))

        # ex. 15.1.4.
# class Cat:
#     pass
#
#
# a = Cat()
# b = Cat()
# c = a
# print(a == b)  # False — різні об'єкти
# print(a == c)  # True — c це те саме посилання на a

        # ex. 15.2.1.
# class Book:
#     def __init__(self, title, author, pages):
#         self.title = title
#         self.author = author
#         self.pages = pages
#
#
# book = Book("Лісова пісня", "Леся Українка", 128)
# print(f"{book.title} — {book.author}, {book.pages} с.")

        # ex. 15.2.2.
# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
#         self.area = width * height
#
#
# r = Rectangle(4, 6)
# print("Площа:", r.area)

        # ex. 15.2.3.
# class Student:
#     def __init__(self, name):
#         self.name = name
#         self.grades = []
#
#
# s = Student("Оля")
# s.grades.append(10)
# s.grades.append(12)
# print(s.name, s.grades)

        # ex. 15.2.4.
# class Cup:
#     def __init__(self, volume):
#         self.volume = volume
#
#
# c = Cup(250)
# print(c.volume)

        # ex. 15.2.5.
# class Temperature:
#     def __init__(self, celsius):
#         self.celsius = celsius
#         self.fahrenheit = celsius * 9 / 5 + 32
#
#
# t = Temperature(25)
# print(t.celsius, t.fahrenheit)

        # ex. 15.3.1.
# class Cat:
#     def __init__(self, name):
#         self.name = name
#
#     def meow(self):
#         print(f"{self.name}: Мяу!")
#
#
# Cat("Мурка").meow()

        # ex. 15.3.2.
# import math
#
#
# class Circle:
#     def __init__(self, radius):
#         self.radius = radius
#
#     def area(self):
#         return round(math.pi * self.radius ** 2, 2)
#
#     def length(self):
#         return round(2 * math.pi * self.radius, 2)
#
#
# c = Circle(3)
# print(c.area(), c.length())

        # ex. 15.3.3.
# class Student:
#     def __init__(self, name, grades):
#         self.name = name
#         self.grades = grades
#
#     def average(self):
#         return sum(self.grades) / len(self.grades)
#
#
# s = Student("Оля", [10, 8, 12])
# print(f"{s.name}: {s.average()}")

        # ex. 15.3.4.
# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
#
#     def area(self):
#         return self.width * self.height
#
#     def perimeter(self):
#         return 2 * (self.width + self.height)
#
#     def describe(self):
#         return f"{self.width}x{self.height}: площа {self.area()}, периметр {self.perimeter()}"
#
#
# print(Rectangle(3, 7).describe())

        # ex. 15.3.5.
# class Greeter:
#     def __init__(self, name):
#         self.name = name
#
#     def greet(self, hour):
#         if hour < 12:
#             text = "Доброго ранку"
#         elif hour < 18:
#             text = "Доброго дня"
#         else:
#             text = "Доброго вечора"
#         print(f"{text}, {self.name}!")
#
#
# g = Greeter("Оля")
# for h in (9, 14, 20):
#     g.greet(h)

        # ex. 15.4.1.
# class Lamp:
#     def __init__(self):
#         self.is_on = False
#
#     def turn_on(self):
#         self.is_on = True
#
#     def turn_off(self):
#         self.is_on = False
#
#     def status(self):
#         print("Лампа увімкнена" if self.is_on else "Лампа вимкнена")
#
#
# lamp = Lamp()
# lamp.status()
# lamp.turn_on()
# lamp.status()
# lamp.turn_off()
# lamp.status()

        # ex. 15.4.2.
# class Wallet:
#     def __init__(self, money):
#         self.money = money
#
#     def add(self, amount):
#         self.money += amount
#
#     def spend(self, amount):
#         if amount > self.money:
#             print("Не вистачає грошей")
#         else:
#             self.money -= amount
#
#
# w = Wallet(100)
# w.add(50)
# w.spend(200)
# w.spend(120)
# print("Залишок:", w.money)

        # ex. 15.4.3.
# class Car:
#     def __init__(self, brand):
#         self.brand = brand
#         self.km = 0
#
#     def drive(self, distance):
#         self.km += distance
#
#
# a = Car("Toyota")
# b = Car("Skoda")
# a.drive(120)
# a.drive(30)
# b.drive(75)
# print(a.brand, a.km)
# print(b.brand, b.km)

        # ex. 15.4.4.
# class Playlist:
#     def __init__(self):
#         self.songs = []
#
#     def add(self, song):
#         self.songs.append(song)
#
#     def count(self):
#         return len(self.songs)
#
#     def show(self):
#         for i, song in enumerate(self.songs, start=1):
#             print(f"{i}. {song}")
#
#
# p = Playlist()
# p.add("Обійми")
# p.add("Стефанія")
# p.add("Плакала")
# print(p.count())
# p.show()

        # ex. 15.4.5.
# class Student:
#     def __init__(self, name, grades):
#         self.name = name
#         self.grades = grades
#
#     def average(self):
#         return sum(self.grades) / len(self.grades)
#
#
# students = [
#     Student("Оля", [10, 9]),
#     Student("Ніна", [12, 11]),
#     Student("Тарас", [8, 9]),
# ]
# best = max(students, key=lambda s: s.average())
# print(f"Найкращий: {best.name} ({best.average()})")

        # ex. 15.5.1.
# class Pizza:
#     currency = "грн"
#
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#
#     def show(self):
#         print(f"{self.name}: {self.price} {self.currency}")
#
#
# Pizza("Маргарита", 180).show()

        # ex. 15.5.2.
# class Dog:
#     count = 0
#
#     def __init__(self, name):
#         self.name = name
#         Dog.count += 1
#
#
# Dog("Рекс")
# Dog("Бім")
# Dog("Мухтар")
# print("Собак:", Dog.count)

        # ex. 15.5.3.
# class Product:
#     vat = 20
#
#     def __init__(self, price):
#         self.price = price
#
#     def price_with_vat(self):
#         return self.price * (1 + self.vat / 100)
#
#
# print(Product(100).price_with_vat())

        # ex. 15.5.4.
# class Bus:
#     wheels = 6
#
#
# a = Bus()
# b = Bus()
# a.wheels = 8   # створює атрибут саме в об'єкта a
# Bus.wheels = 4  # змінює атрибут класу
# print(a.wheels, b.wheels)
# # Виведе: 8 4

        # ex. 15.5.5.
# class Basket:
#     def __init__(self):
#         self.items = []  # свій список для кожного кошика
#
#     def add(self, item):
#         self.items.append(item)
#
#
# a = Basket()
# b = Basket()
# a.add("хліб")
# b.add("сир")
# print(a.items)
# print(b.items)

        # ex. 15.6.1.
# class Dog:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def __str__(self):
#         return f"{self.name} ({self.age} р.)"
#
#
# rex = Dog("Рекс", 3)
# print(rex)

        # ex. 15.6.2.
# class Product:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#
#     def __str__(self):
#         return f"{self.name} — {self.price:.2f} грн"
#
#
# print(Product("Молоко", 42.5))

        # ex. 15.6.3.
# class Clock:
#     def __init__(self, hours, minutes):
#         self.hours = hours
#         self.minutes = minutes
#
#     def __str__(self):
#         return f"{self.hours:02d}:{self.minutes:02d}"
#
#
# print(Clock(9, 5))

        # ex. 15.6.4.
# class Student:
#     def __init__(self, name, grades):
#         self.name = name
#         self.grades = grades
#
#     def average(self):
#         return sum(self.grades) / len(self.grades)
#
#     def __str__(self):
#         return f"{self.name}: {len(self.grades)} оцінки, середній бал {self.average():.2f}"
#
#
# print(Student("Оля", [10, 11, 10]))

        # ex. 15.6.5.
# class Ticket:
#     def __init__(self, film, row):
#         self.film = film
#         self.row = row
#
#     def __str__(self):
#         return f"Квиток на «{self.film}», ряд {self.row}"  # return замість print
#
#
# print(Ticket("Мавка", 5))

        # ex. 15.7.1.
# class Engine:
#     def __init__(self, power):
#         self.power = power
#
#
# class Car:
#     def __init__(self, brand, engine):
#         self.brand = brand
#         self.engine = engine
#
#
# engine = Engine(150)
# car = Car("Toyota", engine)
# print(f"{car.brand}: {car.engine.power} к.с.")

        # ex. 15.7.2.
# class Book:
#     def __init__(self, title):
#         self.title = title
#
#
# class Shelf:
#     def __init__(self):
#         self.books = []
#
#     def add(self, book):
#         self.books.append(book)
#
#     def count(self):
#         return len(self.books)
#
#     def show(self):
#         for book in self.books:
#             print(book.title)
#
#
# shelf = Shelf()
# shelf.add(Book("Кобзар"))
# shelf.add(Book("Лісова пісня"))
# shelf.add(Book("Тіні забутих предків"))
# print("Книжок:", shelf.count())
# shelf.show()

        # ex. 15.7.3.
# class Item:
#     def __init__(self, name, price, qty):
#         self.name = name
#         self.price = price
#         self.qty = qty
#
#
# class Order:
#     def __init__(self, items):
#         self.items = items
#
#     def total(self):
#         return sum(item.price * item.qty for item in self.items)
#
#
# order = Order([Item("піца", 180, 2), Item("сік", 45, 3)])
# print(f"До сплати: {order.total()} грн")

        # ex. 15.7.4.
# class Student:
#     def __init__(self, name, avg):
#         self.name = name
#         self.avg = avg
#
#
# class Group:
#     def __init__(self, name, students):
#         self.name = name
#         self.students = students
#
#     def average(self):
#         return sum(s.avg for s in self.students) / len(self.students)
#
#     def best(self):
#         return max(self.students, key=lambda s: s.avg)
#
#
# g = Group("10-Б", [Student("Оля", 9), Student("Ніна", 10)])
# print(f"{g.name}: середній {g.average()}, найкращий {g.best().name}")

        # ex. 15.7.5.
# class Song:
#     def __init__(self, title, seconds):
#         self.title = title
#         self.seconds = seconds
#
#
# class Playlist:
#     def __init__(self, songs):
#         self.songs = songs
#
#     def duration(self):
#         total = sum(s.seconds for s in self.songs)
#         minutes, seconds = divmod(total, 60)
#         return f"{minutes}:{seconds:02d}"
#
#
# p = Playlist([Song("A", 200), Song("B", 185), Song("C", 241)])
# print("Тривалість:", p.duration())
