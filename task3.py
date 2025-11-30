import math


def cylinder():
    def circle(r):
        return math.pi * r * r

    r = float(input("Введите радиус цилиндра: "))
    h = float(input("Введите высоту цилиндра: "))

    print("Что считать?")
    print("1 - только боковую поверхность")
    print("2 - полную площадь цилиндра")
    choice = input("Ваш выбор (1/2): ")

    side = 2 * math.pi * r * h

    if choice == "1":
        s = side
    else:
        s = side + 2 * circle(r)

    print("Площадь цилиндра =", s)


cylinder()