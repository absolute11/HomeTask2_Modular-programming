def shift_list(lst, steps):
    n = len(lst)
    if n == 0:
        return lst

    steps = steps % n
    if steps == 0:
        return lst[:]

    new_lst = lst[-steps:] + lst[:-steps]
    return new_lst


line = input("Введите целые числа через пробел: ")
k = int(input("На сколько сдвинуть (шагов): "))

numbers = list(map(int, line.split()))
result = shift_list(numbers, k)

print("Результат сдвига:", result)