        # ex. 4.1.1.
# print('Ресторан "Пузата хата" відкритий з 8:00')

        # ex. 4.1.2.
# print("Ім'я: Тарас, прізвище: Шевченко")

        # ex. 4.1.3.
# print("Хліб\nМолоко\nЯйця")

        # ex. 4.1.4.
# poem = """Реве та стогне Дніпр широкий,
# Сердитий вітер завива."""
# print(poem)

        # ex. 4.1.5.
# print("D:\\Python\\урок4.py")
# print(r"D:\Python\урок4.py")

        # ex. 4.2.1.
# city = "Одеса"
# street = "Дерибасівська"
# print(city + ", вул. " + street)

        # ex. 4.2.2.
# print("~" * 30)

        # ex. 4.2.3.
# print(len("Слава Україні!"))

        # ex. 4.2.4.
# title = input("Назва фільму: ")
# print("=" * len(title))
# print(title)
# print("=" * len(title))

        # ex. 4.2.5.
# price = 120
# qty = 3
# print(str(qty) + " x " + str(price) + " грн = " + str(price * qty) + " грн")

        # ex. 4.2.6.
# done = 7
# total = 10
# print("#" * done + "." * (total - done) + " " + str(done * 100 // total) + "%")

        # ex. 4.3.1.
# s = "Python"
# print(s[0], s[-1])

        # ex. 4.3.2.
# print("Батьківщина"[2])

        # ex. 4.3.3.
# word = "Запоріжжя"
# print(word[len(word) - 2])
# print(word[-2])

        # ex. 4.3.4.
# name = "Ірина"
# surname = "Мельник"
# print(name[0] + ". " + surname[0] + ".")

        # ex. 4.3.5.
# word = input("Слово: ")
# print(word[0] + "-" + word[len(word) // 2] + "-" + word[-1])

        # ex. 4.3.6.
# ticket = "UA-2026-0457"
# print(ticket[0], ticket[-1], len(ticket))

        # ex. 4.4.1.
# print("Програмування"[:7])

        # ex. 4.4.2.
# plate = "AA1234BC"
# print(plate[:2])
# print(plate[2:6])
# print(plate[-2:])

        # ex. 4.4.3.
# print("Слава"[::-1])

        # ex. 4.4.4.
# print("К1и2ї3в4"[::2])

        # ex. 4.4.5.
# word = "Пайтон"
# print(word[0] + "і" + word[3:])

        # ex. 4.4.6.
# date = "12.11.2026"
# print(date[6:] + "-" + date[3:5] + "-" + date[:2])

        # ex. 4.5.1.
# print("київ".upper())

        # ex. 4.5.2.
# print("  hello world ".strip().title())

        # ex. 4.5.3.
# print("Сьогодні дощ, завтра дощ".replace("дощ", "сонце"))

        # ex. 4.5.4.
# city = "  оДЕСА "
# print("Місто:", city.strip().capitalize())

        # ex. 4.5.5.
# title = "Мій Звіт За Листопад"
# print(title.lower().replace(" ", "_") + ".txt")

        # ex. 4.5.6.
# print("ха-ха-ха-ха".replace("ха", "хі", 2))

        # ex. 4.6.1.
# print("молоко".count("о"))

        # ex. 4.6.2.
# name = "report.docx"
# print(name.endswith(".docx"))
# print(name.startswith("rep"))

        # ex. 4.6.3.
# print("Я люблю Python".find("Python"))

        # ex. 4.6.4.
# text = "Ми хочемо миру"
# print("мир" in text)  # True
# print("Мир" in text)  # False — регістр має значення

        # ex. 4.6.5.
# email = input("Email: ")
# login = email[:email.find("@")]
# domain = email[email.find("@") + 1:]
# print("Логін:", login)
# print("Домен:", domain)

        # ex. 4.6.6.
# year = input("Рік: ")
# print(year.isdigit())
# print(len(year))

        # ex. 4.7.1.
# print("червоний,жовтий,зелений".split(","))

        # ex. 4.7.2.
# print(len("Мама мила раму дуже довго".split()))

        # ex. 4.7.3.
# print(" | ".join(["Python", "JavaScript", "Go"]))

        # ex. 4.7.4.
# surname, name, patronymic = "Шевченко Тарас Григорович".split()
# print(name, surname)

        # ex. 4.7.5.
# date = input("Дата: ")
# print(".".join(date.split("-")))

        # ex. 4.7.6.
# a, b, c = input("Три оцінки: ").split()
# total = int(a) + int(b) + int(c)
# print("Сума:", total)
# print("Середнє:", round(total / 3, 1))

        # ex. 4.8.1.
# product = "Ноутбук"
# price = 24999
# print(f"{product} коштує {price} грн")

        # ex. 4.8.2.
# print(f"{2 / 3:.2f}")

        # ex. 4.8.3.
# print(f"{1500000:,} грн")

        # ex. 4.8.4.
# print(f"{'Python':-^20}")

        # ex. 4.8.5.
# name = input("Ім'я: ")
# score = float(input("Бал: "))
# print(f"Студент: {name} | Бал: {score:.2f}")

        # ex. 4.8.6.
# print(f"{'Кава':<12}{65:>8.2f}")
# print(f"{'Круасан':<12}{48.5:>8.2f}")
