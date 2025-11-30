def count_numbers(nums):
    counts = {}
    for x in nums:
        if x in counts:
            counts[x] += 1
        else:
            counts[x] = 1

    for number in sorted(counts):
        print(number, "встречается", counts[number], "раз(а)")


line = input("Введите целые числа через пробел: ")
lst = list(map(int, line.split()))
count_numbers(lst)