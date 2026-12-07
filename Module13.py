        # ex. 13.1.1.
# f = open("name.txt", "w", encoding="utf-8")
# f.write("Єгор")
# f.close()
#
# f = open("name.txt", encoding="utf-8")
# text = f.read()
# f.close()
# print(text)

        # ex. 13.1.2.
# with open("city.txt", "w", encoding="utf-8") as f:
#     f.write("Моє улюблене місто — Одеса")
#
# with open("city.txt", encoding="utf-8") as f:
#     print(f.read())

        # ex. 13.1.3.
# with open("test.txt", "w", encoding="utf-8") as f:
#     f.write("Текст")
# print(f.closed)  # True — після блоку with файл закрито

        # ex. 13.1.4.
# try:
#     with open("nonexistent.txt", encoding="utf-8") as f:
#         print(f.read())
# except FileNotFoundError:
#     print("Файл не знайдено")

        # ex. 13.1.5.
# with open("python.txt", "w", encoding="utf-8") as f:
#     f.write("Python — це просто!")
#
# with open("python.txt", encoding="utf-8") as f:
#     text = f.read()
# print("Символів:", len(text))

        # ex. 13.2.1.
# with open("day.txt", "w", encoding="utf-8") as f:
#     f.write("Понеділок")
# with open("day.txt", "w", encoding="utf-8") as f:
#     f.write("Вівторок")
#
# with open("day.txt", encoding="utf-8") as f:
#     print(f.read())
# # Режим "w" стирає старий вміст, тому лишилось лише «Вівторок»

        # ex. 13.2.2.
# with open("shop.txt", "w", encoding="utf-8") as f:
#     f.write("хліб\nсир\n")
# with open("shop.txt", "a", encoding="utf-8") as f:
#     f.write("яблука\n")
#
# with open("shop.txt", encoding="utf-8") as f:
#     print(f.read())

        # ex. 13.2.3.
# import os
# if os.path.exists("unique.txt"):
#     os.remove("unique.txt")  # щоб код можна було запускати повторно
#
# for _ in range(2):
#     try:
#         with open("unique.txt", "x", encoding="utf-8") as f:
#             f.write("Перший запис")
#         print("Створено")
#     except FileExistsError:
#         print("Вже існує")

        # ex. 13.2.4.
# with open("numbers.txt", "w", encoding="utf-8") as f:
#     for i in range(1, 6):
#         f.write(f"{i}\n")
#
# with open("numbers.txt", encoding="utf-8") as f:
#     print(f.read())

        # ex. 13.2.5.
# def add_entry(text):
#     with open("diary.txt", "a", encoding="utf-8") as f:
#         f.write(f"- {text}\n")
#
#
# add_entry("Прокинувся")
# add_entry("Вивчав Python")
# add_entry("Ліг спати")
#
# with open("diary.txt", encoding="utf-8") as f:
#     print(f.read())

        # ex. 13.3.1.
# with open("cities.txt", "w", encoding="utf-8") as f:
#     f.write("Київ\nЛьвів\nОдеса\n")
#
# with open("cities.txt", encoding="utf-8") as f:
#     lines = f.readlines()
# print("Рядків:", len(lines))

        # ex. 13.3.2.
# with open("cities.txt", "w", encoding="utf-8") as f:
#     f.write("Київ\nЛьвів\nОдеса\n")
#
# with open("cities.txt", encoding="utf-8") as f:
#     for i, line in enumerate(f, start=1):
#         print(f"{i}. {line.strip()}")

        # ex. 13.3.3.
# with open("queue.txt", "w", encoding="utf-8") as f:
#     f.write("Оля\nТарас\nІрина\n")
#
# with open("queue.txt", encoding="utf-8") as f:
#     first = f.readline().strip()
# print("Перший у черзі:", first)

        # ex. 13.3.4.
# with open("grades.txt", "w", encoding="utf-8") as f:
#     f.write("10\n12\n8\n")
#
# total = 0
# count = 0
# with open("grades.txt", encoding="utf-8") as f:
#     for line in f:
#         total += int(line)
#         count += 1
# print("Середня оцінка:", total / count)

        # ex. 13.3.5.
# with open("words.txt", "w", encoding="utf-8") as f:
#     f.write("кіт\nчерепаха\nпес\nхом'як\n")
#
# with open("words.txt", encoding="utf-8") as f:
#     words = [line.strip() for line in f]
# print(max(words, key=len))

        # ex. 13.3.6.
# with open("server.log", "w", encoding="utf-8") as f:
#     f.write("INFO старт\nERROR немає мережі\nINFO вхід\nERROR диск заповнено\n")
#
# count = 0
# with open("server.log", encoding="utf-8") as f:
#     for line in f:
#         if line.startswith("ERROR"):
#             print(line.strip())
#             count += 1
# print("Помилок:", count)

        # ex. 13.4.1.
# with open("names.txt", "w", encoding="utf-8") as f:
#     f.write("Оля\n")
#     f.write("Тарас\n")
#     f.write("Іра\n")
#
# with open("names.txt", encoding="utf-8") as f:
#     print(f.read())

        # ex. 13.4.2.
# lines = ["молоко\n", "сир\n", "масло\n"]
# with open("dairy.txt", "w", encoding="utf-8") as f:
#     f.writelines(lines)
#
# with open("dairy.txt", encoding="utf-8") as f:
#     print(f.read())

        # ex. 13.4.3.
# with open("weather.txt", "w", encoding="utf-8") as f:
#     print("Київ:", 5, end=", дощ\n", file=f)
#     print("Львів:", 3, end=", хмарно\n", file=f)
#
# with open("weather.txt", encoding="utf-8") as f:
#     print(f.read())

        # ex. 13.4.4.
# with open("table7.txt", "w", encoding="utf-8") as f:
#     for i in range(1, 6):
#         f.write(f"7 x {i} = {7 * i}\n")
#
# with open("table7.txt", encoding="utf-8") as f:
#     print(f.read())

        # ex. 13.4.5.
# with open("raw.txt", "w", encoding="utf-8") as f:
#     f.write("  оля\nТАРАС \nіра\n")
#
# with open("raw.txt", encoding="utf-8") as src, open("clean.txt", "w", encoding="utf-8") as dst:
#     for line in src:
#         dst.write(line.strip().capitalize() + "\n")
#
# with open("clean.txt", encoding="utf-8") as f:
#     print(f.read())

        # ex. 13.4.6.
# grades = {"Оля": 10, "Тарас": 12, "Іра": 8}
# with open("grades_sorted.txt", "w", encoding="utf-8") as f:
#     for name, grade in sorted(grades.items(), key=lambda x: x[1], reverse=True):
#         f.write(f"{name}: {grade}\n")
#
# with open("grades_sorted.txt", encoding="utf-8") as f:
#     print(f.read())

        # ex. 13.5.1.
# from pathlib import Path
#
# p = Path("today.txt")
# p.write_text("Сьогодні вивчаю pathlib", encoding="utf-8")
# print(p.read_text(encoding="utf-8"))

        # ex. 13.5.2.
# from pathlib import Path
#
# p = Path("secret.txt")
# if p.exists():
#     p.unlink()  # щоб код можна було запускати повторно
# print(p.exists())
# p.write_text("таємниця", encoding="utf-8")
# print(p.exists())

        # ex. 13.5.3.
# from pathlib import Path
#
# folder = Path("notes")
# folder.mkdir(exist_ok=True)
# file = folder / "monday.txt"
# file.write_text("Англійська о 10:00", encoding="utf-8")
# print(file.exists())
# print(file.name)

        # ex. 13.5.4.
# from pathlib import Path
#
# p = Path("docs") / "report_final.pdf"
# print(p.stem)
# print(p.suffix)

        # ex. 13.5.5.
# from pathlib import Path
#
# for name in ["a.txt", "b.txt", "c.txt", "table.csv"]:
#     Path(name).write_text("", encoding="utf-8")
#
# txt_files = list(Path(".").glob("*.txt"))
# print("Текстових файлів:", len(txt_files))

        # ex. 13.5.6.
# from pathlib import Path
#
#
# def visit():
#     p = Path("counter.txt")
#     count = int(p.read_text(encoding="utf-8")) if p.exists() else 0
#     count += 1
#     p.write_text(str(count), encoding="utf-8")
#     return count
#
#
# print(visit())
# print(visit())
# print(visit())

        # ex. 13.6.1.
# import csv
#
# with open("movies.csv", "w", encoding="utf-8", newline="") as f:
#     writer = csv.writer(f)
#     writer.writerow(["title", "year"])
#     writer.writerow(["Тіні забутих предків", 1965])
#     writer.writerow(["Захар Беркут", 2019])
#     writer.writerow(["Довбуш", 2023])
#
# with open("movies.csv", encoding="utf-8") as f:
#     print(f.read())

        # ex. 13.6.2.
# import csv
#
# with open("movies.csv", "w", encoding="utf-8", newline="") as f:
#     f.write("title,year\nТіні забутих предків,1965\nЗахар Беркут,2019\nДовбуш,2023\n")
#
# with open("movies.csv", encoding="utf-8", newline="") as f:
#     reader = csv.reader(f)
#     next(reader)  # пропускаємо заголовок
#     for row in reader:
#         print(row[0])

        # ex. 13.6.3.
# import csv
#
# with open("weather.csv", "w", encoding="utf-8", newline="") as f:
#     f.write("day,temp\nПн,4\nВт,7\nСр,1\nЧт,6\n")
#
# temps = []
# with open("weather.csv", encoding="utf-8", newline="") as f:
#     for row in csv.DictReader(f):
#         temps.append(int(row["temp"]))
# print("Середня температура:", sum(temps) / len(temps))

        # ex. 13.6.4.
# import csv
#
# with open("prices.csv", "w", encoding="utf-8", newline="") as f:
#     f.write("name,price\nХліб,30\nСир,180\nМолоко,45\nМасло,95\n")
#
# with open("prices.csv", encoding="utf-8", newline="") as f:
#     for row in csv.DictReader(f):
#         if int(row["price"]) < 50:
#             print(row["name"], row["price"], "грн")

        # ex. 13.6.5.
# import csv
#
# with open("excel.csv", "w", encoding="utf-8", newline="") as f:
#     f.write("товар;сума\nКава;65\nЧай;40\nТорт;120\n")
#
# total = 0
# with open("excel.csv", encoding="utf-8", newline="") as f:
#     reader = csv.reader(f, delimiter=";")
#     next(reader)
#     for row in reader:
#         total += int(row[1])
# print("Разом:", total, "грн")

        # ex. 13.6.6.
# import csv
#
# with open("trips.csv", "w", encoding="utf-8", newline="") as f:
#     writer = csv.writer(f)
#     writer.writerow(["date", "transport"])
#     for day, t in enumerate(["метро", "автобус", "метро", "трамвай", "метро", "автобус"], start=1):
#         writer.writerow([f"{day}.11", t])
#
# counts = {}
# with open("trips.csv", encoding="utf-8", newline="") as f:
#     for row in csv.DictReader(f):
#         t = row["transport"]
#         counts[t] = counts.get(t, 0) + 1
#
# for t in sorted(counts):
#     print(t, counts[t])

        # ex. 13.7.1.
# import json
#
# book = {"title": "Кайдашева сім'я", "author": "Нечуй-Левицький", "pages": 224}
# print(json.dumps(book, ensure_ascii=False))

        # ex. 13.7.2.
# import json
#
# weather = json.loads('{"city": "Дніпро", "temp": 18, "rain": true}')
# print(f"{weather['city']}: {weather['temp']} градусів")
# print("Парасолька:", weather["rain"])

        # ex. 13.7.3.
# import json
#
# films = ["Мавка", "Памфір", "Шлях"]
# with open("films.json", "w", encoding="utf-8") as f:
#     json.dump(films, f, ensure_ascii=False)
#
# with open("films.json", encoding="utf-8") as f:
#     loaded = json.load(f)
# print("Фільмів:", len(loaded))
# print("Перший:", loaded[0])

        # ex. 13.7.4.
# import json
#
# print(json.dumps({"level": 3, "lives": 2}, indent=4))

        # ex. 13.7.5.
# import json
#
# with open("save.json", "w", encoding="utf-8") as f:
#     json.dump({"level": 1, "score": 250, "items": ["меч"]}, f, ensure_ascii=False)
#
# with open("save.json", encoding="utf-8") as f:
#     game = json.load(f)
# game["level"] += 1
# game["items"].append("щит")
#
# with open("save.json", "w", encoding="utf-8") as f:
#     json.dump(game, f, ensure_ascii=False, indent=2)
#
# with open("save.json", encoding="utf-8") as f:
#     print(f.read())

        # ex. 13.7.6.
# import csv
# import json
#
# with open("menu.csv", "w", encoding="utf-8", newline="") as f:
#     f.write("dish,price\nБорщ,90\nВареники,75\n")
#
# menu = []
# with open("menu.csv", encoding="utf-8", newline="") as f:
#     for row in csv.DictReader(f):
#         menu.append({"dish": row["dish"], "price": int(row["price"])})
#
# with open("menu.json", "w", encoding="utf-8") as f:
#     json.dump(menu, f, ensure_ascii=False)
#
# print(json.dumps(menu, ensure_ascii=False))
