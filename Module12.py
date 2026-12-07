        # ex. 12.1.1.
# menu = {"борщ": 90, "вареники": 75}
# print(menu["борщ"])

        # ex. 12.1.2.
# days = ["Понеділок", "Вівторок", "Середа"]
# print(days[2])

        # ex. 12.1.3.
# name = "оля"
# print(name.capitalize())

        # ex. 12.1.4.
# price = "99.90"
# print(float(price) * 2)

        # ex. 12.1.5.
# def full_name(first, last):
#     return first + " " + last
#
#
# name = full_name("Оля", "Коваль")
# print(name.upper())

        # ex. 12.2.1.
# try:
#     n = int(input("Число: "))
#     print(100 / n)
# except ZeroDivisionError:
#     print("На нуль ділити не можна")

        # ex. 12.2.2.
# try:
#     weight = float("12.5кг")
#     print(weight)
# except ValueError:
#     print("Неправильна вага")

        # ex. 12.2.3.
# codes = {"Київ": "044", "Львів": "032"}
# try:
#     print(codes["Харків"])
# except KeyError:
#     print("Місто не знайдено")

        # ex. 12.2.4.
# temps = [3, 5, 4, 7, 6, 2, 1]
# try:
#     day = int(input("Номер дня: "))
#     print(temps[day])
# except IndexError:
#     print("Такого дня немає")

        # ex. 12.2.5.
# grades = ["10", "11", "н/а", "9", ""]
# total = 0
# skipped = 0
# for g in grades:
#     try:
#         total += int(g)
#     except ValueError:
#         skipped += 1
# print("Сума:", total)
# print("Пропущено:", skipped)

        # ex. 12.3.1.
# fruits = ["Яблуко", "Груша", "Слива"]
# for s in ["1", "x", "9"]:
#     try:
#         print(fruits[int(s)])
#     except ValueError:
#         print("Індекс — це ціле число")
#     except IndexError:
#         print("Такого номера немає")

        # ex. 12.3.2.
# try:
#     float("2,5")
# except ValueError as e:
#     print(f"Помилка: {e}")

        # ex. 12.3.3.
# stock = {"олівці": "25", "ручки": "багато"}
# for item in ["олівці", "ручки", "гумки"]:
#     try:
#         print(item, int(stock[item]))
#     except (ValueError, KeyError):
#         print(f"Помилка для {item}")

        # ex. 12.3.4.
# for value in [5, 0, "5"]:
#     try:
#         print(100 / value)
#     except Exception as e:
#         print(type(e).__name__)

        # ex. 12.3.5.
# try:
#     n = int("п'ять")
# except ValueError:  # конкретний виняток має бути першим
#     print("Не число")
# except Exception:
#     print("Щось не так")

        # ex. 12.4.1.
# try:
#     n = int("15")
# except ValueError:
#     print("Не число")
# else:
#     print("Квадрат:", n ** 2)

        # ex. 12.4.2.
# try:
#     n = int("п'ять")
# except ValueError:
#     print("Не число")
# else:
#     print("Квадрат:", n ** 2)
# finally:
#     print("Перевірку завершено")

        # ex. 12.4.3.
# def safe_div(a, b):
#     try:
#         return a / b
#     except ZeroDivisionError:
#         return None
#     finally:
#         print("Ділення завершено")
#
#
# print(safe_div(10, 4))
# print(safe_div(1, 0))

        # ex. 12.4.4.
# try:
#     print("A")
# except ValueError:
#     print("B")
# else:
#     print("C")
# finally:
#     print("D")
# # Виведе: A C D

        # ex. 12.4.5.
# for s in ["3", "x", "0"]:
#     try:
#         result = 12 / int(s)
#     except ValueError:
#         print("Не число")
#     except ZeroDivisionError:
#         print("Ділення на нуль")
#     else:
#         print(result)
#     finally:
#         print("---")

        # ex. 12.5.1.
# def check_temperature(t):
#     if t < -273:
#         raise ValueError("Нижче абсолютного нуля")
#     return t
#
#
# for t in (20, -300):
#     try:
#         print(check_temperature(t))
#     except ValueError as e:
#         print("Помилка:", e)

        # ex. 12.5.2.
# def make_username(name):
#     name = name.strip().lower()
#     if not name:
#         raise ValueError("Ім'я порожнє")
#     return name
#
#
# for n in (" Оля ", "   "):
#     try:
#         print(make_username(n))
#     except ValueError as e:
#         print("Помилка:", e)

        # ex. 12.5.3.
# def discount(price, percent):
#     if not 0 <= percent <= 100:
#         raise ValueError("Знижка має бути від 0 до 100")
#     return price * (1 - percent / 100)
#
#
# print(discount(800, 25))
# try:
#     discount(800, 120)
# except ValueError as e:
#     print("Помилка:", e)

        # ex. 12.5.4.
# def pay(balance, cost):
#     if cost > balance:
#         raise ValueError(f"Не вистачає {cost - balance} грн")
#     return balance - cost
#
#
# print(pay(200, 150))
# try:
#     pay(50, 120)
# except ValueError as e:
#     print(e)

        # ex. 12.5.5.
# def get_seat(seats, n):
#     if not 1 <= n <= len(seats):
#         raise IndexError(f"Місця {n} немає")
#     return seats[n - 1]
#
#
# seats = ["A", "B", "C"]
# for n in (2, 0, 4):
#     try:
#         print(get_seat(seats, n))
#     except IndexError as e:
#         print(e)

        # ex. 12.6.1.
# class EmptyCartError(Exception):
#     pass
#
#
# def checkout(cart):
#     if not cart:
#         raise EmptyCartError("Кошик порожній")
#     return sum(cart)
#
#
# for cart in ([120, 80], []):
#     try:
#         print(checkout(cart))
#     except EmptyCartError as e:
#         print(e)

        # ex. 12.6.2.
# class WrongPinError(Exception):
#     pass
#
#
# def check_pin(pin):
#     if pin != "1234":
#         raise WrongPinError("Невірний PIN")
#     return "Доступ дозволено"
#
#
# try:
#     print(check_pin("0000"))
# except WrongPinError as e:
#     print(e)

        # ex. 12.6.3.
# class GameOverError(Exception):
#     pass
#
#
# try:
#     raise GameOverError("Рахунок: 1500")
# except Exception as e:
#     print(f"{type(e).__name__}: {e}")

        # ex. 12.6.4.
# class TemperatureError(Exception):
#     pass
#
#
# class TooColdError(TemperatureError):
#     pass
#
#
# class TooHotError(TemperatureError):
#     pass
#
#
# def check_water(t):
#     if t < 35:
#         raise TooColdError("Холодна")
#     if t > 40:
#         raise TooHotError("Гаряча")
#     return "Вода ідеальна"
#
#
# for t in (30, 37, 45):
#     try:
#         print(check_water(t))
#     except TemperatureError as e:
#         print(type(e).__name__, e)

        # ex. 12.6.5.
# class LowBatteryError(Exception):
#     pass
#
#
# def drive(km, battery):
#     need = km * 2
#     if need > battery:
#         raise LowBatteryError(f"Заряду вистачить лише на {battery // 2} км")
#     return battery - need
#
#
# print(drive(10, 80))
# try:
#     drive(20, 30)
# except LowBatteryError as e:
#     print(e)

        # ex. 12.7.1.
# while True:
#     try:
#         guests = int(input("Кількість гостей: "))
#         break
#     except ValueError:
#         print("Потрібне ціле число")
# print("Столів:", -(-guests // 4))

        # ex. 12.7.2.
# while True:
#     try:
#         height = float(input("Зріст у метрах: "))
#     except ValueError:
#         print("Потрібне число")
#         continue
#     if 0.5 <= height <= 2.5:
#         break
#     print("Зріст має бути від 0.5 до 2.5")
# print("Зріст:", height)

        # ex. 12.7.3.
# while True:
#     answer = input("Продовжити? (так/ні): ").strip().lower()
#     if answer in ("так", "ні"):
#         break
#     print("Відповідай так або ні")
# print("Відповідь:", answer)

        # ex. 12.7.4.
# while True:
#     try:
#         a = float(input("Перше число: "))
#         b = float(input("Друге число: "))
#         print("Результат:", a / b)
#         break
#     except ValueError:
#         print("Потрібні числа")
#     except ZeroDivisionError:
#         print("На нуль ділити не можна")

        # ex. 12.7.5.
# months = ["Січень", "Лютий", "Березень", "Квітень", "Травень", "Червень",
#           "Липень", "Серпень", "Вересень", "Жовтень", "Листопад", "Грудень"]
# while True:
#     try:
#         n = int(input("Номер місяця (1–12): "))
#     except ValueError:
#         print("Потрібне ціле число")
#         continue
#     if 1 <= n <= 12:
#         break
#     print("Номер має бути від 1 до 12")
# print(months[n - 1])

        # ex. 12.8.1.
# def rectangle_area(a, b):
#     assert a > 0 and b > 0, "Сторони мають бути додатні"
#     return a * b
#
#
# print(rectangle_area(3, 4))

        # ex. 12.8.2.
# def is_even(n):
#     return n % 2 == 0
#
#
# assert is_even(4)
# assert not is_even(7)
# assert is_even(0)
# print("Тести пройдено")

        # ex. 12.8.3.
# try:
#     n = int("сім")
# except ValueError:
#     print("Не число")

        # ex. 12.8.4.
# km = ["5", "7.5", "x", "3"]
# total = 0
# for k in km:
#     try:
#         total += float(k)
#     except ValueError:
#         print("Пропущено:", k)
# print(total)
