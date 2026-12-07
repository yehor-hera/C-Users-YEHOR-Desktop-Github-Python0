        # ex. 9.1.1.
# capitals = {"Україна": "Київ", "Франція": "Париж", "Японія": "Токіо"}
# print(capitals["Франція"])

        # ex. 9.1.2.
# book = {
#     "title": "Кобзар",
#     "author": "Тарас Шевченко",
#     "year": 1840,
# }
# print(f"«{book['title']}», {book['author']}, {book['year']}")

        # ex. 9.1.3.
# stock = {"яблука": 50, "груші": 0}
# print(stock.get("банани", 0))

        # ex. 9.1.4.
# print(len({"a": 1, "b": 2, "a": 3}))
# # Виведе 2: ключ "a" повторюється, лишається останнє значення

        # ex. 9.1.5.
# weather = {"Київ": 5, "Львів": 3, "Одеса": 9}
# city = input("Місто: ")
# temp = weather.get(city, "немає даних")
# print(f"Температура: {temp}")

        # ex. 9.2.1.
# prices = {"кава": 45, "чай": 30}
# prices["какао"] = 50
# prices["кава"] = 48
# print(prices)

        # ex. 9.2.2.
# team = {"воротар": "Андрій", "захисник": "Богдан", "нападник": "Віктор"}
# removed = team.pop("захисник")
# print("Видалено:", removed)
# print(team)

        # ex. 9.2.3.
# lessons = {"пн": "математика", "вт": "історія"}
# if "ср" in lessons:
#     print("Є урок")
# else:
#     print("Вихідний")

        # ex. 9.2.4.
# scores = {"Оля": 120, "Марко": 95}
# scores["Марко"] += 30
# print(scores)

        # ex. 9.2.5.
# loot = [("зілля", 2), ("меч", 1), ("зілля", 3)]
# inventory = {}
# for item, qty in loot:
#     if item in inventory:
#         inventory[item] += qty
#     else:
#         inventory[item] = qty
# print(inventory)

        # ex. 9.3.1.
# weather = {"Київ": 5, "Львів": 3, "Харків": 1}
# for city, temp in weather.items():
#     print(f"{city}: {temp}°C")

        # ex. 9.3.2.
# order = {"піца": 220, "кола": 45, "салат": 120}
# print("Разом:", sum(order.values()), "грн")

        # ex. 9.3.3.
# order = {"піца": 220, "кола": 45, "салат": 120}
# print(", ".join(order.keys()))

        # ex. 9.3.4.
# marks = {"Оля": 12, "Тарас": 7, "Віра": 10, "Денис": 9}
# for name, mark in marks.items():
#     if mark >= 10:
#         print(name)

        # ex. 9.3.5.
# prices = {"ручка": 18, "зошит": 25, "олівець": 12, "гумка": 8}
# cheapest = min(prices, key=prices.get)
# print(f"Найдешевше: {cheapest} — {prices[cheapest]} грн")

        # ex. 9.3.6.
# prices = {"кава": 50, "чай": 30}
# for name in prices:
#     prices[name] = round(prices[name] * 1.1)
# print(prices)

        # ex. 9.4.1.
# counts = {}
# for ch in "ананас":
#     counts[ch] = counts.get(ch, 0) + 1
# print(counts)

        # ex. 9.4.2.
# votes = ["Мавка", "Дюна", "Мавка", "Шрек", "Мавка", "Дюна"]
# counts = {}
# for v in votes:
#     counts[v] = counts.get(v, 0) + 1
# print(counts)

        # ex. 9.4.3.
# grades = [8, 10, 8, 12, 10, 8]
# counts = {}
# for g in grades:
#     counts[g] = counts.get(g, 0) + 1
# for grade, n in counts.items():
#     print(f"{grade}: {n}")

        # ex. 9.4.4.
# numbers = [3, 8, 5, 12, 7, 6, 1]
# result = {"парні": 0, "непарні": 0}
# for n in numbers:
#     if n % 2 == 0:
#         result["парні"] += 1
#     else:
#         result["непарні"] += 1
# print(result)

        # ex. 9.4.5.
# words = "так ні так так може ні".split()
# counts = {}
# for w in words:
#     counts[w] = counts.get(w, 0) + 1
# best = max(counts, key=counts.get)
# print(f"Найчастіше: {best} ({counts[best]})")

        # ex. 9.4.6.
# spending = [("пн", 120), ("вт", 80), ("пн", 45), ("ср", 200), ("вт", 20)]
# totals = {}
# for day, amount in spending:
#     totals[day] = totals.get(day, 0) + amount
# print(totals)

        # ex. 9.5.1.
# shop = {"name": "Продуктовий", "products": ["хліб", "молоко", "сир"]}
# print(shop["products"][1])
# print(len(shop["products"]))

        # ex. 9.5.2.
# prices = {
#     "біля дому": {"молоко": 45, "хліб": 30},
#     "супермаркет": {"молоко": 41, "хліб": 28},
# }
# for shop, items in prices.items():
#     print(f"{shop}: молоко {items['молоко']} грн")

        # ex. 9.5.3.
# journal = {"Оля": {"математика": 12, "історія": 10}}
# journal["Віра"] = {"математика": 11, "історія": 12}
# print(journal["Віра"]["історія"])

        # ex. 9.5.4.
# products = [
#     {"name": "Навушники", "in_stock": True},
#     {"name": "Мишка", "in_stock": False},
#     {"name": "Клавіатура", "in_stock": True},
# ]
# for item in products:
#     if item["in_stock"]:
#         print(item["name"])

        # ex. 9.5.5.
# cart = [
#     {"name": "Зошит", "price": 25, "qty": 4},
#     {"name": "Ручка", "price": 18, "qty": 3},
#     {"name": "Рюкзак", "price": 650, "qty": 1},
# ]
# total = sum(item["price"] * item["qty"] for item in cart)
# print(f"Разом: {total} грн")

        # ex. 9.5.6.
# marks = {"Оля": [10, 12, 11], "Тарас": [9, 8, 10]}
# for student, scores in marks.items():
#     avg = sum(scores) / len(scores)
#     print(f"{student}: {avg}")

        # ex. 9.6.1.
# print({n: n ** 3 for n in range(1, 5)})

        # ex. 9.6.2.
# cities = ["Київ", "Львів", "Ужгород"]
# print({c: len(c) for c in cities})

        # ex. 9.6.3.
# goods = {"навушники": 450, "чохол": 90, "кабель": 120, "плівка": 60}
# print({name: price for name, price in goods.items() if price < 100})

        # ex. 9.6.4.
# marks = {"Тарас": 9, "Анна": 12, "Мирон": 10}
# for name in sorted(marks):
#     print(name, marks[name])

        # ex. 9.6.5.
# table = {"Динамо": 25, "Шахтар": 28, "Зоря": 19, "Дніпро": 22}
# ranking = sorted(table.items(), key=lambda item: item[1], reverse=True)
# for place, (team, points) in enumerate(ranking, start=1):
#     print(f"{place}. {team} — {points}")

        # ex. 9.6.6.
# euro = {"кава": 2.5, "сендвіч": 4.0}
# uah = {name: round(price * 44) for name, price in euro.items()}
# print(uah)

        # ex. 9.7.1.
# profile = {"name": "Тарас", "age": 16}
# profile.update({"age": 17, "city": "Дніпро"})
# print(profile)

        # ex. 9.7.2.
# a = {"lang": "en"}
# b = {}
# a.setdefault("lang", "uk")
# b.setdefault("lang", "uk")
# print(a)
# print(b)

        # ex. 9.7.3.
# cart = {"яблука": 2, "банани": 3}
# copy = cart.copy()
# copy["яблука"] = 5
# print(cart)
# print(copy)

        # ex. 9.7.4.
# words = ["сон", "день", "ніч", "ранок", "вечір", "обід"]
# groups = {}
# for w in words:
#     groups.setdefault(len(w), []).append(w)
# print(groups)

        # ex. 9.7.5.
# shop1 = {"хліб": 40, "молоко": 25}
# shop2 = {"молоко": 30, "сир": 12}
# total = shop1.copy()
# for item, qty in shop2.items():
#     total[item] = total.get(item, 0) + qty
# print(total)
# print(shop1)
