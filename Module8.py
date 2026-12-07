        # ex. 8.1.1.
# seasons = ("зима", "весна", "літо", "осінь")
# print(seasons)
# print(len(seasons))

        # ex. 8.1.2.
# film = ("Мавка",)
# print(film)
# print(type(film))

        # ex. 8.1.3.
# prices = (120, 85, 240, 60)
# print(prices[0])
# print(prices[-1])
# print(max(prices))
# print(sum(prices))

        # ex. 8.1.4.
# grades = (9, 11, 7, 12, 11, 11)
# print(grades.count(11))
# print(grades.index(12))

        # ex. 8.1.5.
# route = ("Київ", "Житомир", "Рівне", "Львів")
# for i, city in enumerate(route, start=1):
#     print(f"{i}. {city}")

        # ex. 8.2.1.
# rgb = (255, 128, 0)
# new_rgb = (rgb[0], 200, rgb[2])
# print(new_rgb)

        # ex. 8.2.2.
# team = ("Андрій", "Марія")
# team = team + ("Тарас",)
# print(team)

        # ex. 8.2.3.
# temps = (12, 8, 15, 10)
# print(tuple(sorted(temps)))

        # ex. 8.2.4.
# t = (1, 2, 3)
# u = t + (4,)
# print(t, u)
# # Виведе: (1, 2, 3) (1, 2, 3, 4)

        # ex. 8.2.5.
# products = ("хліб", "сир", "молоко")
# items = list(products)
# items.remove("сир")
# products = tuple(items)
# print(products)

        # ex. 8.3.1.
# city = ("Одеса", "Чорне море", 1794)
# name, sea, founded = city
# print(f"{name}: {sea}, засн. {founded}")

        # ex. 8.3.2.
# left = "ліво"
# right = "право"
# left, right = right, left
# print(left, right)

        # ex. 8.3.3.
# basket = [("хліб", 28), ("молоко", 42), ("сир", 95)]
# for name, price in basket:
#     print(f"{name}: {price} грн")

        # ex. 8.3.4.
# basket = [("хліб", 28), ("молоко", 42), ("сир", 95)]
# total = 0
# for name, price in basket:
#     total += price
# print("Разом:", total, "грн")

        # ex. 8.3.5.
# room = (8, 5)
# width, length = room
# print("Площа:", width * length)
# print("Периметр:", 2 * (width + length))

        # ex. 8.3.6.
# a, b, c = 1, 2, 3
# a, b, c = b, c, a
# print(a, b, c)

        # ex. 8.4.1.
# weeks, days = divmod(45, 7)
# print(f"{weeks} тижнів і {days} дні")

        # ex. 8.4.2.
# hryvnias, kopecks = divmod(1375, 100)
# print(f"{hryvnias} грн {kopecks} коп")

        # ex. 8.4.3.
# grades = [(10, "Марко"), (12, "Віра"), (8, "Денис")]
# for grade, name in sorted(grades, reverse=True):
#     print(f"{name} — {grade}")

        # ex. 8.4.4.
# matches = [("Динамо", 3), ("Шахтар", 1), ("Карпати", 2)]
# best_team, best_goals = matches[0]
# for team, goals in matches:
#     if goals > best_goals:
#         best_team, best_goals = team, goals
# print(f"Найбільше голів: {best_team} ({best_goals})")

        # ex. 8.4.5.
# busy = {(0, 0), (2, 3), (4, 1)}
# for cell in [(2, 3), (1, 1)]:
#     print(f"{cell}:", "Зайнято" if cell in busy else "Вільно")

        # ex. 8.5.1.
# print(len(set([5, 3, 5, 1, 3, 5, 8])))

        # ex. 8.5.2.
# cities = ["Харків", "Дніпро", "Харків", "Полтава", "Дніпро"]
# print(sorted(set(cities)))

        # ex. 8.5.3.
# word = "паляниця"
# print("Літер:", len(word))
# print("Різних:", len(set(word)))
# print("Є повтори" if len(set(word)) < len(word) else "Без повторів")

        # ex. 8.5.4.
# members = {"Оля", "Марко", "Віра"}
# print("Марко" in members)
# print("Денис" in members)

        # ex. 8.5.5.
# genres = ["драма", "комедія", "драма", "жахи", "комедія"]
# for i, genre in enumerate(sorted(set(genres)), start=1):
#     print(f"{i}. {genre}")

        # ex. 8.6.1.
# skills = set()
# skills.add("Python")
# skills.add("Git")
# skills.add("Python")
# print(len(skills))

        # ex. 8.6.2.
# products = {"молоко", "яйця", "борошно", "цукор"}
# products.remove("яйця")
# print(sorted(products))

        # ex. 8.6.3.
# products = {"молоко", "яйця", "борошно", "цукор"}
# products.discard("сіль")
# print(len(products))

        # ex. 8.6.4.
# grades = set()
# for _ in range(4):
#     grades.add(int(input("Оцінка: ")))
# print("Різних оцінок:", len(grades))

        # ex. 8.6.5.
# numbers = [3, 1, 3, 2, 1, 4]
# seen = set()
# result = []
# for n in numbers:
#     if n not in seen:
#         seen.add(n)
#         result.append(n)
# print(result)

        # ex. 8.7.1.
# ana = {"Дюна", "Аватар", "Мавка"}
# ivan = {"Мавка", "Дюна", "Шрек"}
# print(sorted(ana & ivan))

        # ex. 8.7.2.
# ana = {"Дюна", "Аватар", "Мавка"}
# ivan = {"Мавка", "Дюна", "Шрек"}
# print(sorted(ana - ivan))

        # ex. 8.7.3.
# ana = {"Дюна", "Аватар", "Мавка"}
# ivan = {"Мавка", "Дюна", "Шрек"}
# print(sorted(ana | ivan))

        # ex. 8.7.4.
# print(set(["яблука", "груші", "сливи"]) == set(["сливи", "яблука", "груші", "яблука"]))

        # ex. 8.7.5.
# correct = {1, 3, 4}
# chosen = {1, 2, 4}
# print("Вгадав:", sorted(correct & chosen))
# print("Зайве:", sorted(chosen - correct))
# print("Пропустив:", sorted(correct - chosen))

        # ex. 8.7.6.
# print(set("літо") <= set("політика"))
