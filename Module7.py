        # ex. 7.1.1.
# cities = ["Київ", "Львів", "Одеса", "Харків", "Дніпро"]
# print(cities)
# print(len(cities))

        # ex. 7.1.2.
# cities = ["Київ", "Львів", "Одеса", "Харків", "Дніпро"]
# print(cities[0])
# print(cities[-1])

        # ex. 7.1.3.
# grades = [7, 10, 12, 9, 11, 8]
# print(grades[:3])
# print(grades[-2:])

        # ex. 7.1.4.
# numbers = list(range(10, 51, 10))
# print(numbers)

        # ex. 7.1.5.
# winter = ["грудень", "січень", "лютий"]
# print(winter[::-1])

        # ex. 7.1.6.
# players = ["Оля", "Тарас", "Іра", "Марко", "Яна", "Денис", "Віка", "Богдан"]
# print(players[::2])
# print(players[1::2])

        # ex. 7.2.1.
# menu = ["кава", "чай", "сік"]
# menu[1] = "какао"
# print(menu)

        # ex. 7.2.2.
# shopping = []
# shopping.append("хліб")
# shopping.append("масло")
# shopping.append("сир")
# print(shopping)
# print(len(shopping))

        # ex. 7.2.3.
# queue = ["Іван", "Ніна", "Олег"]
# queue.insert(0, "Терміновий")
# print(queue)

        # ex. 7.2.4.
# playlist = ["Інтро", "Хіт", "Балада", "Фінал"]
# playlist.remove("Балада")
# last = playlist.pop()
# print(last)
# print(playlist)

        # ex. 7.2.5.
# grades = []
# for _ in range(4):
#     grades.append(int(input("Оцінка: ")))
# print(grades)

        # ex. 7.2.6.
# todo = ["пошта", "аптека"]
# todo.extend(["банк", "ринок"])
# done = todo.pop(0)
# print("Виконано:", done)
# print("Залишилось:", todo)

        # ex. 7.3.1.
# products = ["хліб", "сир", "молоко"]
# if "молоко" in products:
#     print("Молоко вже в списку")
# else:
#     print("Треба купити молоко")

        # ex. 7.3.2.
# votes = ["за", "проти", "за", "за", "утримався", "проти"]
# print("За:", votes.count("за"))
# print("Проти:", votes.count("проти"))

        # ex. 7.3.3.
# grades = [9, 11, 7, 12, 10]
# print("Сума:", sum(grades))
# print("Середнє:", sum(grades) / len(grades))
# print("Найменша:", min(grades))
# print("Найбільша:", max(grades))

        # ex. 7.3.4.
# prices = [320, 45, 999, 150, 75]
# print(sorted(prices))
# print(sorted(prices, reverse=True))

        # ex. 7.3.5.
# surnames = ["Шевченко", "Бондар", "Коваль", "Мельник"]
# print(sorted(surnames))
# print(surnames)

        # ex. 7.3.6.
# prices = [89, 45, 120, 45, 300]
# cheapest = min(prices)
# print(f"Найдешевше: {cheapest} грн, позиція {prices.index(cheapest)}")

        # ex. 7.4.1.
# for friend in ["Оля", "Тарас", "Яна"]:
#     print(f"Привіт, {friend}!")

        # ex. 7.4.2.
# temps = [3, 7, 5, 9, 6]
# total = 0
# for t in temps:
#     total += t
# print("Середня:", total / len(temps))

        # ex. 7.4.3.
# steps = ["Закип'ятити воду", "Засипати макарони", "Варити 10 хвилин"]
# for i, step in enumerate(steps, start=1):
#     print(f"{i}. {step}")

        # ex. 7.4.4.
# grades = [7, 10, 12, 5, 11, 9]
# good = []
# for g in grades:
#     if g >= 10:
#         good.append(g)
# print(good)

        # ex. 7.4.5.
# prices = [100, 250, 80]
# for i in range(len(prices)):
#     prices[i] = round(prices[i] * 1.1)
# print(prices)

        # ex. 7.4.6.
# words = ["кіт", "черепаха", "пес", "папуга"]
# longest = words[0]
# number = 1
# for i, w in enumerate(words, start=1):
#     if len(w) > len(longest):
#         longest = w
#         number = i
# print(f"Найдовше: {longest} (номер {number})")

        # ex. 7.5.1.
# a = [1, 2]
# b = a.copy()  # копія, а не друге ім'я того самого списку
# b.append(3)
# print(a)
# print(b)

        # ex. 7.5.2.
# grades = [10, 8, 11]
# backup = grades.copy()
# grades.clear()
# print(backup)
# print(grades)

        # ex. 7.5.3.
# x = [5, 6]
# y = x
# z = x[:]
# print(x == z, x is z, x is y)
# # Виведе: True False True

        # ex. 7.5.4.
# base = ["суп", "каша"]
# monday = base.copy()
# monday.append("млинці")
# tuesday = base.copy()
# tuesday.append("сирники")
# print(base)
# print(monday)
# print(tuesday)

        # ex. 7.6.1.
# table = [[1, 2, 3], [4, 5, 6]]
# print(table[0])
# print(table[1][2])

        # ex. 7.6.2.
# matrix = [[3, 1, 4], [1, 5, 9], [2, 6, 5]]
# for row in matrix:
#     print(*row)

        # ex. 7.6.3.
# matrix = [[3, 1, 4], [1, 5, 9], [2, 6, 5]]
# total = 0
# for row in matrix:
#     for n in row:
#         total += n
# print("Сума:", total)

        # ex. 7.6.4.
# hall = [[0, 0, 0], [0, 0, 0]]
# hall[1][2] = 1
# for row in hall:
#     print(row)

        # ex. 7.6.5.
# grades = [[10, 12, 11], [6, 8, 7], [9, 9, 12]]
# for i, row in enumerate(grades, start=1):
#     print(f"Учень {i}: {sum(row) / len(row):.1f}")

        # ex. 7.6.6.
# m = [[3, 1, 4], [1, 5, 9], [2, 6, 5]]
# total = 0
# for i in range(len(m)):
#     total += m[i][i]
# print("Сума діагоналі:", total)

        # ex. 7.7.1.
# print([n ** 3 for n in range(1, 6)])

        # ex. 7.7.2.
# words = ["кіт", "черепаха", "пес"]
# print([len(w) for w in words])

        # ex. 7.7.3.
# print([n for n in range(1, 21) if n % 2 == 1])

        # ex. 7.7.4.
# words = ["кіт", "пес", "кава", "сир", "книга"]
# print([w for w in words if w.startswith("к")])

        # ex. 7.7.5.
# text = "Тел: 067-123-45-67"
# digits = [int(ch) for ch in text if ch.isdigit()]
# print(digits)
# print(sum(digits))

        # ex. 7.7.6.
# scores = [75, 40, 90, 59, 60]
# print(["зараховано" if s >= 60 else "не зараховано" for s in scores])

        # ex. 7.8.1.
# for fruit in "яблуко груша слива".split():
#     print(fruit)

        # ex. 7.8.2.
# print("Слів:", len("Python простий і дуже популярний".split()))

        # ex. 7.8.3.
# numbers = input("Числа через пробіл: ").split()
# print(sum(int(n) for n in numbers))

        # ex. 7.8.4.
# print("-".join(["2026", "11", "12"]))

        # ex. 7.8.5.
# words = "я люблю python".split()
# print(" ".join(w.capitalize() for w in words))

        # ex. 7.8.6.
# print(" ".join("#" + w for w in "python цикли списки".split()))
