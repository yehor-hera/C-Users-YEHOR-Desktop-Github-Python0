        # ex. 6.1.1.
# i = 0
# while i < 4:
#     print("Я вчу Python")
#     i += 1

        # ex. 6.1.2.
# i = 1
# while i <= 7:
#     print(i)
#     i += 1

        # ex. 6.1.3.
# n = 10
# while n >= 1:
#     print(n, end=" ")
#     n -= 1
# print()
# print("З Новим роком!")

        # ex. 6.1.4.
# i = 1
# while i <= 15:
#     print(i, end=" ")
#     i += 2
# print()

        # ex. 6.1.5.
# i = 1
# while i <= 3:
#     print(i)
#     i += 1  # без цього рядка цикл нескінченний

        # ex. 6.1.6.
# n = 1
# while n < 100:
#     print(n, end=" ")
#     n *= 2
# print()

        # ex. 6.2.1.
# saved = 0
# days = 0
# while saved < 500:
#     saved += 40
#     days += 1
# print("Днів:", days, "сума:", saved)

        # ex. 6.2.2.
# temp = 90
# minutes = 0
# while temp > 60:
#     temp -= 7
#     minutes += 1
# print("Можна пити через", minutes, "хв")

        # ex. 6.2.3.
# while True:
#     password = input("Пароль: ")
#     if password == "python123":
#         print("Вхід виконано")
#         break

        # ex. 6.2.4.
# speed = 0
# seconds = 0
# while speed < 100:
#     speed += 12
#     seconds += 1
# print(f"Секунд: {seconds}, швидкість: {speed} км/год")

        # ex. 6.2.5.
# n = 2026
# total = 0
# while n > 0:
#     total += n % 10
#     n //= 10
# print("Сума цифр:", total)

        # ex. 6.2.6.
# while True:
#     message = input("Повідомлення: ")
#     if message == "":
#         break
#     print("Символів:", len(message))

        # ex. 6.3.1.
# for i in range(1, 11):
#     print(i)

        # ex. 6.3.2.
# for i in range(2, 21, 2):
#     print(i, end=" ")
# print()

        # ex. 6.3.3.
# for i in range(5, 0, -1):
#     print(i)
# print("Пуск!")

        # ex. 6.3.4.
# for i in range(1, 11):
#     print(f"9 x {i} = {9 * i}")

        # ex. 6.3.5.
# n = int(input("n = "))
# for i in range(1, n + 1):
#     print("Ура!", i)

        # ex. 6.3.6.
# for i in range(50, -1, -5):
#     print(i, end=" ")
# print()

        # ex. 6.4.1.
# for letter in "Оксана":
#     print(letter)

        # ex. 6.4.2.
# count = 0
# for ch in "мама мила раму":
#     if ch == "м":
#         count += 1
# print(count)

        # ex. 6.4.3.
# for ch in "кава":
#     print(ch.upper(), end=" ")
# print()

        # ex. 6.4.4.
# password = "qwe12rty345"
# digits = 0
# for ch in password:
#     if ch.isdigit():
#         digits += 1
# print("Цифр:", digits)

        # ex. 6.4.5.
# result = ""
# for ch in "Python":
#     result = ch + result
# print(result)

        # ex. 6.4.6.
# for i, ch in enumerate("сир", start=1):
#     print(f"{i}: {ch}")

        # ex. 6.5.1.
# for n in range(100, 200):
#     if n % 13 == 0:
#         print("Знайдено:", n)
#         break

        # ex. 6.5.2.
# for n in range(1, 21):
#     if n % 3 == 0:
#         continue
#     print(n, end=" ")
# print()

        # ex. 6.5.3.
# result = ""
# for ch in "клавіатура":
#     if ch in "аеєиіїоуюя":
#         continue
#     result += ch
# print(result)

        # ex. 6.5.4.
# result = ""
# for ch in "програма":
#     if ch == "а":
#         break
#     result += ch
# print(result)

        # ex. 6.5.5.
# for ch in "sunflower":
#     if ch.isdigit():
#         print("Є цифра")
#         break
# else:
#     print("Цифр немає")

        # ex. 6.5.6.
# total = 0
# n = 0
# while total <= 100:
#     n += 1
#     total += n
# print(f"Число: {n}, сума: {total}")

        # ex. 6.6.1.
# for row in range(4):
#     for col in range(6):
#         print("#", end="")
#     print()

        # ex. 6.6.2.
# for i in range(1, 5):
#     print(str(i) * i)

        # ex. 6.6.3.
# for a in range(1, 4):
#     for b in range(1, 4):
#         print(f"{a} x {b} = {a * b}")

        # ex. 6.6.4.
# for row in range(3):
#     for col in range(3):
#         print(f"({row},{col})", end=" ")
#     print()

        # ex. 6.6.5.
# for i in range(5, 0, -1):
#     print("*" * i)

        # ex. 6.6.6.
# for row in range(1, 4):
#     for seat in range(1, 5):
#         print(f"Р{row}М{seat}", end=" ")
#     print()

        # ex. 6.7.1.
# total = 0
# for n in range(1, 51):
#     total += n
# print("Сума:", total)

        # ex. 6.7.2.
# count = 0
# for n in range(1, 201):
#     if n % 10 == 7:
#         count += 1
# print("Кількість:", count)

        # ex. 6.7.3.
# result = 1
# for n in range(1, 7):
#     result *= n
# print("6! =", result)

        # ex. 6.7.4.
# product = 1
# for n in range(2, 11, 2):
#     product *= n
# print("Добуток:", product)

        # ex. 6.7.5.
# total = 0
# biggest = 0
# for _ in range(3):
#     price = float(input("Ціна: "))
#     total += price
#     if price > biggest:
#         biggest = price
# print("Разом:", total)
# print("Найбільша ціна:", biggest)

        # ex. 6.7.6.
# found = False
# for ch in "пРивіт":
#     if ch.isupper():
#         found = True
# if found:
#     print("Є велика літера")
# else:
#     print("Великих літер немає")

        # ex. 6.8.1.
# while True:
#     n = float(input("Додатне число: "))
#     if n > 0:
#         break
# print("Дякую! Ти ввів", int(n))

        # ex. 6.8.2.
# attempts = 0
# while True:
#     answer = input("Столиця України? ")
#     attempts += 1
#     if answer == "Київ":
#         print("Правильно! Спроб:", attempts)
#         break

        # ex. 6.8.3.
# total = 0
# while True:
#     n = int(input("Число (0 — кінець): "))
#     if n == 0:
#         break
#     total += n
# print("Сума:", total)

        # ex. 6.8.4.
# for attempt in range(3):
#     if input("Пароль: ") == "secret":
#         print("Вхід виконано")
#         break
# else:
#     print("Акаунт заблоковано")

        # ex. 6.8.5.
# while True:
#     text = input("Оцінка фільму (1–5): ")
#     if not text.isdigit():
#         print("Потрібне число")
#         continue
#     rating = int(text)
#     if 1 <= rating <= 5:
#         break
#     print("Від 1 до 5!")
# print(f"Дякуємо за оцінку {rating}!")

        # ex. 6.8.6.
# total = 0
# while True:
#     choice = input("1 - кава (40), 2 - чай (25), 0 - кінець: ")
#     if choice == "0":
#         break
#     elif choice == "1":
#         total += 40
#     elif choice == "2":
#         total += 25
#     else:
#         print("Немає такого пункту")
# print("До сплати:", total, "грн")
