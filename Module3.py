        # ex. 3.1.1.
# print(1234 + 5678)
# print(1000 - 1)
# print(12 * 12)

        # ex. 3.1.2.
# students = 29
# print("Повних команд:", students // 4)
# print("Без команди:", students % 4)

        # ex. 3.1.3.
# n = 98765
# print(n % 10)
# print(n // 10)

        # ex. 3.1.4.
# print(3 ** 4)
# print(144 ** 0.5)

        # ex. 3.1.5.
# seconds = 500
# print(seconds // 60, "хв", seconds % 60, "с")

        # ex. 3.1.6.
# days = 100
# print(days // 7, "тижнів і", days % 7, "дн.")

        # ex. 3.2.1.
# print((2 + 3) * (4 - 1) + 4)
# print(2 + 3 * (4 + 1) + 2)  # будь-який варіант, що дає 19

        # ex. 3.2.2.
# print((10 + 11 + 9) / 3)

        # ex. 3.2.3.
# print(10 - 2 * 3 + 1)  # 5
# print(2 ** 2 * 3)      # 12

        # ex. 3.2.4.
# print(3 * 25 + 2 * 15 + 3)

        # ex. 3.2.5.
# a = 7
# b = 4
# print(2 * (a + b))

        # ex. 3.2.6.
# print((1 + 2 + 3 + 4) ** 2)  # 100 — спочатку сума, потім степінь
# print(1 + 2 + 3 + 4 ** 2)    # 22 — степінь має вищий пріоритет

        # ex. 3.3.1.
# score = 0
# score += 100
# score += 50
# score -= 30
# print(score)

        # ex. 3.3.2.
# price = 400
# price *= 2
# price -= 150
# print(price)

        # ex. 3.3.3.
# level = 1
# lives = 3
# coins = 10
# level += 1
# lives -= 1
# coins *= 3
# print(level, lives, coins)

        # ex. 3.3.4.
# x = 10
# x += 5    # 15
# x //= 4   # 3
# x **= 2   # 9
# print(x)

        # ex. 3.3.5.
# savings = 0
# for _ in range(6):
#     savings += 20
# savings -= 50
# print(savings)

        # ex. 3.3.6.
# n = 7
# n += 3
# print(n)
# n *= 4
# print(n)
# n //= 5
# print(n)
# n %= 5
# print(n)

        # ex. 3.4.1.
# print(round(12.6789))
# print(round(12.6789, 2))

        # ex. 3.4.2.
# print(max(198, 205, 193))
# print(min(198, 205, 193))

        # ex. 3.4.3.
# print(abs(-7 - 4))

        # ex. 3.4.4.
# print(round(1 / 7, 3))

        # ex. 3.4.5.
# print(max(0, 450 - 300))
# print(max(0, 250 - 300))

        # ex. 3.4.6.
# print(round(2.5))  # 2
# print(round(3.5))  # 4
# print(round(4.5))  # 4
# # Python округлює «до парного» (банківське округлення)

        # ex. 3.5.1.
# import math
#
# print(math.sqrt(81))
# print(round(math.sqrt(50), 2))

        # ex. 3.5.2.
# import math
#
# print(math.ceil(20 / 6))

        # ex. 3.5.3.
# import math
#
# print(round(math.pi * 10 ** 2, 1))

        # ex. 3.5.4.
# import math
#
# print(math.floor(7.99))  # 7
# print(math.ceil(7.01))   # 8

        # ex. 3.5.5.
# import math
#
# print(math.ceil(30 / 8))

        # ex. 3.5.6.
# import math
#
# print(math.sqrt(4 ** 2 + 3 ** 2))

        # ex. 3.6.1.
# print(0.7 + 0.1)
# print(round(0.7 + 0.1, 2))

        # ex. 3.6.2.
# print(19.9 * 3)
# print(round(19.9 * 3, 2))

        # ex. 3.6.3.
# total_kop = 2 * 4550 + 1225
# print(total_kop // 100, "грн", total_kop % 100, "коп.")

        # ex. 3.6.4.
# print(2.5e3)  # 2500.0 (2.5 × 10³)
# print(5e-2)   # 0.05 (5 × 10⁻²)

        # ex. 3.6.5.
# print(1 / 3 * 3)  # 1.0 — похибка при множенні «компенсується»
# print(0.1 * 3)    # 0.30000000000000004

        # ex. 3.7.1.
# price = 2400
# print("Ціна зі знижкою:", price * (1 - 25 / 100))

        # ex. 3.7.2.
# print((12 + 15 + 9) / 3)

        # ex. 3.7.3.
# f = 98.6
# print(round((f - 32) * 5 / 9, 1))

        # ex. 3.7.4.
# length = float(input("Довжина (м): "))
# width = float(input("Ширина (м): "))
# print("Площа:", length * width)
# print("Периметр:", 2 * (length + width))

        # ex. 3.7.5.
# minutes = int(input("Тривалість фільму (хв): "))
# print(minutes // 60, "год", minutes % 60, "хв")

        # ex. 3.7.6.
# with_vat = 1200
# without_vat = with_vat / 1.2
# print("Без ПДВ:", without_vat)
# print("ПДВ:", with_vat - without_vat)

        # ex. 3.8.1.
# import random
#
# random.seed(1)
# print(random.randint(1, 6), random.randint(1, 6))

        # ex. 3.8.2.
# import random
#
# random.seed(5)
# print("Оцінка:", random.randint(1, 12))

        # ex. 3.8.3.
# import random
#
# random.seed(0)
# days = ["понеділок", "вівторок", "середа", "четвер", "п'ятниця"]
# print(random.choice(days))

        # ex. 3.8.4.
# import random
#
# random.seed(4)
# print(random.choice(["Оля", "Петро", "Іра", "Марко"]))

        # ex. 3.8.5.
# import random
#
# random.seed(101)
# print(random.randint(1, 49), random.randint(1, 49), random.randint(1, 49))
