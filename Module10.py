        # ex. 10.1.1.
# def stars():
#     print("**********")
#
#
# stars()
# stars()

        # ex. 10.1.2.
# def school_bell():
#     print("Дзвоник! Перерва 10 хвилин.")
#
#
# school_bell()

        # ex. 10.1.3.
# def menu():
#     print("1. Борщ")
#     print("2. Вареники")
#     print("3. Узвар")
#
#
# menu()

        # ex. 10.1.4.
# def count_to_five():
#     for i in range(1, 6):
#         print(i, end=" ")
#     print()
#
#
# count_to_five()

        # ex. 10.1.5.
# def hello():
#     print("Hi")
#
#
# hello()

        # ex. 10.2.1.
# def greet_student(name):
#     print(f"Вітаю, {name}! Гарного навчання.")
#
#
# greet_student("Оля")
# greet_student("Максим")

        # ex. 10.2.2.
# def print_temp(city, temp):
#     print(f"{city}: {temp} °C")
#
#
# print_temp("Київ", 5)
# print_temp("Львів", 3)

        # ex. 10.2.3.
# def square(n):
#     print(f"{n} у квадраті = {n * n}")
#
#
# square(5)
# square(12)

        # ex. 10.2.4.
# def sing(syllable, times):
#     print(syllable * times)
#
#
# sing("ля", 3)

        # ex. 10.2.5.
# def print_receipt(product, price, qty):
#     print(f"{product}: {qty} x {price} = {price * qty} грн")
#
#
# print_receipt("Яблука", 25, 3)

        # ex. 10.2.6.
# def table_row(n):
#     for i in range(1, 6):
#         print(n * i, end=" ")
#     print()
#
#
# table_row(3)

        # ex. 10.3.1.
# def triple(n):
#     return n * 3
#
#
# print(triple(4) + triple(5))

        # ex. 10.3.2.
# import math
#
#
# def circle_area(r):
#     return round(math.pi * r ** 2, 2)
#
#
# print(circle_area(3))

        # ex. 10.3.3.
# def full_name(first, last):
#     return f"{last} {first}"
#
#
# print(full_name("Тарас", "Шевченко"))

        # ex. 10.3.4.
# def average(a, b, c):
#     return (a + b + c) / 3
#
#
# print(average(10, 11, 12))

        # ex. 10.3.5.
# def total(price, qty):
#     return price * qty  # return замість print
#
#
# bill = total(25, 4) + total(30, 2)
# print(bill)

        # ex. 10.3.6.
# def uah_to_usd(uah, rate):
#     return round(uah / rate, 2)
#
#
# print(uah_to_usd(1000, 41.5))

        # ex. 10.4.1.
# def max_of_two(a, b):
#     if a > b:
#         return a
#     return b
#
#
# print(max_of_two(3, 8))

        # ex. 10.4.2.
# def ticket_price(age):
#     if age < 7:
#         return 0
#     elif age < 18:
#         return 50
#     return 100
#
#
# for age in (5, 12, 30):
#     print(ticket_price(age))

        # ex. 10.4.3.
# def is_vowel(letter):
#     return letter.lower() in "аеєиіїоуюя"
#
#
# print(is_vowel("О"))
# print(is_vowel("б"))

        # ex. 10.4.4.
# def rect(w, h):
#     return w * h, 2 * (w + h)
#
#
# area, perimeter = rect(4, 3)
# print(f"Площа: {area}, периметр: {perimeter}")

        # ex. 10.4.5.
# def first_negative(numbers):
#     for n in numbers:
#         if n < 0:
#             return n
#     return None
#
#
# print(first_negative([3, 5, -2, -7]))
# print(first_negative([1, 2]))

        # ex. 10.4.6.
# def split_name(full):
#     first, last = full.split()
#     return first, last
#
#
# first, last = split_name("Тарас Шевченко")
# print(f"Ім'я: {first}, прізвище: {last}")

        # ex. 10.5.1.
# def welcome(name, city="Київ"):
#     print(f"{name} з міста {city}")
#
#
# welcome("Оля")
# welcome("Тарас", "Полтава")

        # ex. 10.5.2.
# def price_with_vat(price, vat=20):
#     return price * (1 + vat / 100)
#
#
# print(price_with_vat(100))
# print(price_with_vat(100, vat=7))

        # ex. 10.5.3.
# def make_line(length=10, symbol="-"):
#     print(symbol * length)
#
#
# make_line()
# make_line(5, "*")
# make_line(symbol="=")

        # ex. 10.5.4.
# def book_ticket(city, date, seats):
#     print(f"{city}, {date}, місць: {seats}")
#
#
# book_ticket(date="01.09", seats=3, city="Харків")

        # ex. 10.5.5.
# def order_pizza(name, size=30, extra_cheese=False):
#     cheese = "з додатковим сиром" if extra_cheese else "без додаткового сиру"
#     print(f"Піца {name}, {size} см, {cheese}")
#
#
# order_pizza("Маргарита")
# order_pizza("Пепероні", extra_cheese=True)
# order_pizza("Гавайська", size=40)

        # ex. 10.5.6.
# def countdown(start=5, step=1):
#     for i in range(start, 0, -step):
#         print(i, end=" ")
#     print()
#
#
# countdown()
# countdown(10, step=3)

        # ex. 10.6.1.
# def cube(n):
#     """Повертає куб числа n."""
#     return n ** 3
#
#
# print(cube(3))
# print(cube.__doc__)

        # ex. 10.6.2.
# def double(x):
#     return x * 2
#
#
# def quadruple(x):
#     return double(double(x))
#
#
# print(quadruple(5))

        # ex. 10.6.3.
# def is_adult(age):
#     return age >= 18
#
#
# def can_buy_ticket(age, has_money):
#     return is_adult(age) and has_money
#
#
# print(can_buy_ticket(20, True))
# print(can_buy_ticket(16, True))

        # ex. 10.6.4.
# def border(n):
#     print("+" + "-" * n + "+")
#
#
# def frame(text):
#     border(len(text))
#     print("|" + text + "|")
#     border(len(text))
#
#
# frame("Привіт!")

        # ex. 10.6.5.
# def average(numbers):
#     return sum(numbers) / len(numbers)
#
#
# def report(name, grades):
#     print(f"{name}: середній бал {average(grades)}")
#
#
# report("Оля", [10, 11, 12, 9])

        # ex. 10.7.1.
# x = 10
#
#
# def f():
#     x = 3  # локальна змінна, не змінює глобальну
#     print(x)
#
#
# f()
# print(x)
# # Виведе: 3, потім 10

        # ex. 10.7.2.
# def calc():
#     total = 40 + 55
#     return total
#
#
# total = calc()
# print("Разом:", total)

        # ex. 10.7.3.
# def deposit(balance, amount):
#     return balance + amount
#
#
# balance = 0
# balance = deposit(balance, 500)
# balance = deposit(balance, 200)
# print("Баланс:", balance)

        # ex. 10.7.4.
# VAT = 20
#
#
# def price_with_vat(price):
#     return price * (1 + VAT / 100)
#
#
# print(price_with_vat(250))

        # ex. 10.7.5.
# def add_grade(grades, grade):
#     grades.append(grade)
#
#
# journal = []
# add_grade(journal, 10)
# add_grade(journal, 12)
# add_grade(journal, 9)
# print(journal, len(journal))

        # ex. 10.8.1.
# def room_area(width, length):
#     return width * length
#
#
# def laminate_cost(area, price_m2):
#     return area * price_m2
#
#
# area = room_area(4, 5)
# print(f"Площа: {area} м², вартість: {laminate_cost(area, 450)} грн")

        # ex. 10.8.2.
# def get_discount(total):
#     if total >= 1000:
#         return 10
#     elif total >= 500:
#         return 5
#     return 0
#
#
# def final_total(total):
#     return total * (1 - get_discount(total) / 100)
#
#
# for t in (1200, 600, 300):
#     print(final_total(t))

        # ex. 10.8.3.
# def ask_number(prompt):
#     return int(input(prompt))
#
#
# def main():
#     a = ask_number("Перше число: ")
#     b = ask_number("Друге число: ")
#     print("Сума:", a + b)
#
#
# main()  # вводимо 7 і 5

        # ex. 10.8.4.
# def count_vowels(word):
#     count = 0
#     for ch in word.lower():
#         if ch in "аеєиіїоуюя":
#             count += 1
#     return count
#
#
# def describe(word):
#     print(f"У слові «{word}» {count_vowels(word)} голосних")
#
#
# describe("програма")

        # ex. 10.8.5.
# def letter(score):
#     if score >= 90:
#         return "A"
#     elif score >= 80:
#         return "B"
#     elif score >= 70:
#         return "C"
#     return "D"
#
#
# def print_journal(journal):
#     for name, score in journal.items():
#         print(f"{name}: {score} ({letter(score)})")
#
#
# print_journal({"Оля": 95, "Тарас": 72, "Іра": 85})
