def count_div_3(start, end):
    k = 0
    for x in range(start, end + 1):
        if x % 3 == 0:
            k += 1
    return k


def count_div_4(start, end):
    k = 0
    for x in range(start, end + 1):
        if x % 4 == 0:
            k += 1
    return k


def count_div_5(start, end):
    k = 0
    for x in range(start, end + 1):
        if x % 5 == 0:
            k += 1
    return k



a = int(input("Начало отрезка: "))
b = int(input("Конец отрезка: "))

print("Делящихся на 3:", count_div_3(a, b))
print("Делящихся на 4:", count_div_4(a, b))
print("Делящихся на 5:", count_div_5(a, b))