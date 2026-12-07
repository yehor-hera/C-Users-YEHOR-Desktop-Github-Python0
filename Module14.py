        # ex. 14.1.1.
# import math
#
# print(math.sqrt(144))
# print(round(math.pi, 3))

        # ex. 14.1.2.
# from math import ceil, floor
#
# print(ceil(7.2))
# print(floor(7.8))

        # ex. 14.1.3.
# import math as m
#
# r = 15
# area = round(m.pi * r ** 2, 2)
# print(f"Площа піци: {area} см²")

        # ex. 14.1.4.
# # Спосіб 1: звертатися через math.
# import math
# print(math.sqrt(49))
#
# # Спосіб 2: імпортувати саму функцію
# from math import sqrt
# print(sqrt(49))

        # ex. 14.1.5.
# from math import factorial as fact
#
# print("Способів:", fact(6))

        # ex. 14.2.1.
# import math
#
# print(math.ceil(20 / 6))

        # ex. 14.2.2.
# import math
#
# a, b = 45, 60
# g = math.gcd(a, b)
# print(f"{a}/{b} = {a // g}/{b // g}")

        # ex. 14.2.3.
# import random
#
# random.seed(5)
# print(random.randint(1, 6), random.randint(1, 6), random.randint(1, 6))

        # ex. 14.2.4.
# import random
#
# random.seed(10)
# print("Переможець:", random.choice(["Оля", "Петро", "Іра", "Максим", "Софія"]))

        # ex. 14.2.5.
# import random
#
# random.seed(3)
# for _ in range(3):
#     a = random.randint(2, 9)
#     b = random.randint(2, 9)
#     print(f"{a} x {b} = {a * b}")

        # ex. 14.2.6.
# import math
#
# new_price = 19.99 * (1 - 10 / 100)
# print(math.isclose(new_price, 17.991))

        # ex. 14.3.1.
# from datetime import date
#
# d = date(2026, 9, 1)
# print(d.strftime("%d.%m.%Y"))

        # ex. 14.3.2.
# from datetime import date
#
# birth = date(2010, 12, 20)
# today = date(2026, 11, 12)
# age = today.year - birth.year
# if (today.month, today.day) < (birth.month, birth.day):
#     age -= 1
# print("Вік:", age)

        # ex. 14.3.3.
# from datetime import date, timedelta
#
# bought = date(2026, 11, 12)
# print("Придатне до:", (bought + timedelta(days=7)).strftime("%d.%m.%Y"))

        # ex. 14.3.4.
# from datetime import date
#
# days = ["понеділок", "вівторок", "середа", "четвер", "п'ятниця", "субота", "неділя"]
# d = date(1991, 8, 24)
# print(days[d.weekday()])

        # ex. 14.3.5.
# from datetime import datetime
#
# today = datetime(2026, 11, 12)
# text = input("Дата події (ДД.ММ.РРРР): ")
# event = datetime.strptime(text, "%d.%m.%Y")
# print("Днів до події:", (event - today).days)

        # ex. 14.3.6.
# from datetime import datetime, timedelta
#
# start = datetime(2026, 11, 12, 19, 40)
# end = start + timedelta(hours=2, minutes=25)
# print("Кінець о", end.strftime("%H:%M"))

        # ex. 14.4.1.
# import time
#
# for i in range(5, 0, -1):
#     print(i)
#     time.sleep(0.1)
# print("Пуск!")

        # ex. 14.4.2.
# import os
#
# print(os.path.join("school", "10-A", "journal.txt"))

        # ex. 14.4.3.
# import os
#
# files = ["cat.jpg", "notes.txt", "dog.jpg", "song.mp3"]
# for name in files:
#     if os.path.splitext(name)[1] == ".jpg":
#         print(name)

        # ex. 14.4.4.
# import os
#
# os.makedirs("homework/math", exist_ok=True)
# os.makedirs("homework/history", exist_ok=True)
# print(sorted(os.listdir("homework")))

        # ex. 14.4.5.
# import os
#
# city = os.environ.get("CITY", "Київ")
# print("Погода для міста", city)

        # ex. 14.4.6.
# import time
#
# for ch in "Привіт":
#     print(ch, end="", flush=True)
#     time.sleep(0.05)
# print()

        # ex. 14.5.1.
# from collections import Counter
#
# grades = [10, 8, 10, 12, 8, 10, 9]
# grade, times = Counter(grades).most_common(1)[0]
# print(f"Найчастіша оцінка: {grade} ({times} рази)")

        # ex. 14.5.2.
# from collections import Counter
#
# print(Counter("колобок")["о"])

        # ex. 14.5.3.
# from collections import defaultdict
#
# groups = defaultdict(list)
# for word in ["яблуко", "груша", "ягода", "гарбуз", "слива"]:
#     groups[word[0]].append(word)
# print(dict(groups))

        # ex. 14.5.4.
# from collections import namedtuple
#
# City = namedtuple("City", "name population")
# cities = [City("Київ", 2952000), City("Львів", 717000), City("Одеса", 1010000)]
# biggest = max(cities, key=lambda c: c.population)
# print(biggest.name, biggest.population)

        # ex. 14.5.5.
# import string
#
# text = "Kyiv2026!"
# letters = sum(1 for ch in text if ch in string.ascii_letters)
# digits = sum(1 for ch in text if ch in string.digits)
# others = len(text) - letters - digits
# print("Літер:", letters, "Цифр:", digits, "Інших:", others)

        # ex. 14.5.6.
# import string
#
# text = "abc xyz"
# result = ""
# for ch in text:
#     if ch in string.ascii_lowercase:
#         index = (string.ascii_lowercase.index(ch) + 1) % 26
#         result += string.ascii_lowercase[index]
#     else:
#         result += ch
# print(result)

        # ex. 14.6.1.
# print("Ім'я:", __name__)
# if __name__ == "__main__":
#     print("Запущено напряму")
# # При прямому запуску: Ім'я: __main__ і Запущено напряму

        # ex. 14.6.2.
# def average(grades):
#     return round(sum(grades) / len(grades), 1)
#
#
# def best(grades):
#     return max(grades)
#
#
# if __name__ == "__main__":
#     grades = [10, 8, 11, 12]
#     print(average(grades))
#     print(best(grades))

        # ex. 14.6.3.
# def km_to_miles(km):
#     return round(km * 0.621, 1)
#
#
# def main():
#     print(km_to_miles(10))
#
#
# if __name__ == "__main__":
#     main()

        # ex. 14.6.4.
# # Файл dice.py:
# #   import random
# #
# #   def roll():
# #       return random.randint(1, 6)
# #
# # Файл main.py (поруч):
# import random
# import dice
#
# random.seed(1)
# print(dice.roll())

        # ex. 14.6.5.
# def uah_to_usd(uah, rate=41.5):
#     return round(uah / rate, 2)
#
#
# def usd_to_uah(usd, rate=41.5):
#     return round(usd * rate, 2)
#
#
# if __name__ == "__main__":
#     print(f"1000 грн = {uah_to_usd(1000)} $")
#     print(f"50 $ = {usd_to_uah(50)} грн")

        # ex. 14.7.1.
# deps = ["requests==2.32.3", "pandas==2.2.3", "flask==3.1.0"]
# for dep in deps:
#     name, version = dep.split("==")
#     print(f"{name}: {version}")

        # ex. 14.7.2.
# helper = {
#     "графіки": "matplotlib",
#     "таблиці": "pandas",
#     "сайт": "flask",
#     "бот": "aiogram",
# }
# task = input("Яка задача? ").strip().lower()
# if task in helper:
#     print("Бібліотека:", helper[task])
# else:
#     print("Не знаю такої задачі")

        # ex. 14.7.3.
# try:
#     import super_charts
# except ImportError as e:
#     print(f"Модуль {e.name} не встановлено")

        # ex. 14.7.4.
# with open("requirements.txt", "w", encoding="utf-8") as f:
#     f.write("requests==2.32.3\nflask==3.1.0\npytest==8.3.4\n")
#
# with open("requirements.txt", encoding="utf-8") as f:
#     lines = [line.strip() for line in f if line.strip()]
# print("Залежностей:", len(lines))

        # ex. 14.7.5.
# import json
#
# deps = ["requests==2.32.3", "pandas==2.2.3", "flask==3.1.0"]
# result = {}
# for dep in deps:
#     name, version = dep.split("==")
#     result[name] = version
#
# with open("deps.json", "w", encoding="utf-8") as f:
#     json.dump(result, f, indent=2)
#
# with open("deps.json", encoding="utf-8") as f:
#     loaded = json.load(f)
# print(loaded["flask"])
