        # ex. 5.1.1.
# print(15 > 7)
# print(3 == 3.0)
# print("a" != "a")

        # ex. 5.1.2.
# temperature = -3
# is_frozen = temperature < 0
# print(is_frozen)

        # ex. 5.1.3.
# print("Python" == "python")           # False
# print("Python".lower() == "python")   # True

        # ex. 5.1.4.
# age = int(input("Вік: "))
# print("Повнолітній:", age >= 18)

        # ex. 5.1.5.
# print("25" < "100")            # False — порівняння як тексту, посимвольно
# print(int("25") < int("100"))  # True — порівняння як чисел

        # ex. 5.2.1.
# balance = 50
# if balance < 100:
#     print("Поповни рахунок")

        # ex. 5.2.2.
# number = int(input("Число: "))
# if number < 0:
#     print("Від'ємне число")
# print("Кінець")

        # ex. 5.2.3.
# password = "12345"
# if len(password) < 8:
#     print("Пароль закороткий")

        # ex. 5.2.4.
# total = int(input("Сума покупки: "))
# if total > 500:
#     print("Безкоштовна доставка!")
# print("Сума:", total, "грн")

        # ex. 5.2.5.
# speed = 72
# if speed > 60:
#     print("Перевищення швидкості!")

        # ex. 5.2.6.
# word = input("Слово: ")
# if word[0] == word[0].upper():
#     print("Схоже на ім'я")

        # ex. 5.3.1.
# n = int(input("Число: "))
# if n > 0:
#     print("Додатне")
# else:
#     print("Нуль або від'ємне")

        # ex. 5.3.2.
# hour = 14
# if hour < 12:
#     print("Доброго ранку")
# elif hour < 18:
#     print("Доброго дня")
# else:
#     print("Доброго вечора")

        # ex. 5.3.3.
# t = float(input("Температура води: "))
# if t <= 0:
#     print("Лід")
# elif t < 100:
#     print("Рідина")
# else:
#     print("Пара")

        # ex. 5.3.4.
# total = float(input("Сума покупки: "))
# if total >= 1000:
#     total *= 0.90
# elif total >= 500:
#     total *= 0.95
# print(f"До сплати: {total:.2f} грн")

        # ex. 5.3.5.
# score = 85
# if score >= 90:
#     print("відмінно")
# elif score >= 75:
#     print("добре")
# elif score >= 60:
#     print("задовільно")

        # ex. 5.3.6.
# month = int(input("Номер місяця (1–12): "))
# if month in (12, 1, 2):
#     print("зима")
# elif 3 <= month <= 5:
#     print("весна")
# elif 6 <= month <= 8:
#     print("літо")
# elif 9 <= month <= 11:
#     print("осінь")
# else:
#     print("Такого місяця немає")

        # ex. 5.4.1.
# temp = 24
# is_sunny = True
# if temp > 20 and is_sunny:
#     print("Йдемо на пляж!")
# else:
#     print("Залишаємось удома")

        # ex. 5.4.2.
# age = int(input("Вік: "))
# if age < 7 or age >= 65:
#     print("Безкоштовно")
# else:
#     print("15 грн")

        # ex. 5.4.3.
# n = int(input("Число: "))
# if 1 <= n <= 100:
#     print("У діапазоні")
# else:
#     print("Поза діапазоном")

        # ex. 5.4.4.
# print(not True)            # False
# print(not (5 > 3))         # False
# print(not "".isdigit())    # True

        # ex. 5.4.5.
# login = input("Логін: ")
# password = input("Пароль: ")
# if login == "admin" and password == "1234":
#     print("Вітаю, адміністраторе!")
# else:
#     print("Доступ заборонено")

        # ex. 5.4.6.
# age = int(input("Вік: "))
# adult = input("Є дорослий поруч? (так/ні): ")
# if age >= 16 or adult == "так":
#     print("Можна")
# else:
#     print("Не можна")

        # ex. 5.5.1.
# is_weekend = True
# weather = "дощ"
# if is_weekend:
#     if weather == "сонце":
#         print("Парк")
#     else:
#         print("Кіно")
# else:
#     print("Робота")

        # ex. 5.5.2.
# login = input("Логін: ")
# if login == "olia":
#     password = input("Пароль: ")
#     if password == "secret":
#         print("Вітаю, Оля!")
#     else:
#         print("Невірний пароль")
# else:
#     print("Користувача не знайдено")

        # ex. 5.5.3.
# text = input("Введи щось: ")
# if text.isdigit():
#     if int(text) % 2 == 0:
#         print("Парне")
#     else:
#         print("Непарне")
# else:
#     print("Це не число")

        # ex. 5.5.4.
# temp = 12
# is_raining = False
# if temp > 0 and not is_raining:
#     print("Їдемо на велосипеді")

        # ex. 5.5.5.
# a = int(input("Перше число: "))
# b = int(input("Друге число: "))
# if a == b:
#     print("Числа рівні")
# elif a < b:
#     print(a)
# else:
#     print(b)

        # ex. 5.6.1.
# comment = input("Коментар: ")
# if not comment.strip():
#     print("Коментар не може бути порожнім")
# else:
#     print("Дякуємо за відгук!")

        # ex. 5.6.2.
# print(bool(0))
# print(bool("False"))
# print(bool(""))
# print(bool(3.5))

        # ex. 5.6.3.
# word = "ґанок"
# if "ґ" in word:
#     print("Є ґ")
# else:
#     print("Немає ґ")

        # ex. 5.6.4.
# password = input("Пароль: ")
# if "!" in password or "?" in password:
#     print("Є спецсимвол")
# else:
#     print("Додай ! або ?")

        # ex. 5.6.5.
# fruit = "слива"
# if fruit == "яблуко" or fruit == "груша":
#     print("Знаю цей фрукт")
# else:
#     print("Не знаю такого фрукта")

        # ex. 5.6.6.
# ch = input("Літера: ")
# if len(ch) != 1 or not ch.isalpha():
#     print("Потрібна одна літера")
# elif ch.lower() in "аеєиіїоуюя":
#     print("Голосна")
# else:
#     print("Приголосна")

        # ex. 5.7.1.
# n = -8
# sign = "від'ємне" if n < 0 else "невід'ємне"
# print(sign)

        # ex. 5.7.2.
# points = 3
# word = "бал" if points == 1 else "бали"
# print(points, word)

        # ex. 5.7.3.
# stars = int(input("Оцінка (1–5): "))
# match stars:
#     case 5:
#         print("Чудово")
#     case 4:
#         print("Добре")
#     case 3:
#         print("Нормально")
#     case 1 | 2:
#         print("Погано")
#     case _:
#         print("Невірна оцінка")

        # ex. 5.7.4.
# color = input("Колір світлофора: ")
# match color:
#     case "зелений":
#         print("Йди")
#     case "жовтий":
#         print("Чекай")
#     case "червоний":
#         print("Стій")
#     case _:
#         print("Невідомий колір")

        # ex. 5.7.5.
# a = float(input("Перше число: "))
# b = float(input("Друге число: "))
# op = input("Операція (+ - * /): ")
# match op:
#     case "+":
#         print(a + b)
#     case "-":
#         print(a - b)
#     case "*":
#         print(a * b)
#     case "/":
#         if b == 0:
#             print("На нуль ділити не можна")
#         else:
#             print(a / b)
#     case _:
#         print("Невідома операція")

        # ex. 5.7.6.
# lang = "uk"
# match lang:
#     case "uk":
#         print("Привіт!")
#     case "en":
#         print("Hello!")
#     case "pl":
#         print("Cześć!")
#     case _:
#         print("?")
