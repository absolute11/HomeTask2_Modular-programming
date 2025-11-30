def diff_lists(a, b):
    res = []
    for i in range(len(a)):
        res.append(a[i] - b[i])
    return res


line1 = input("Введите элементы первого списка через пробел: ")
line2 = input("Введите элементы второго списка через пробел: ")

list1 = list(map(int, line1.split()))
list2 = list(map(int, line2.split()))

if len(list1) != len(list2):
    print("Списки должны быть одинаковой длины")
else:
    result = diff_lists(list1, list2)
    print("Результирующий список:", result)