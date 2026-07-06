a = input("Введите число: ")
a = list(a)
result = 0
for elem in a:
    if elem == "9":
        result += 6
    elif elem == "8":
        result += 7
    elif elem == "7":
        result += 3
    elif elem == "6":
        result += 6
    elif elem == "5":
        result += 5
    elif elem == "4":
        result += 4
    elif elem == "3":
        result += 5
    elif elem == "2":
        result += 5
    elif elem == "1":
        result += 2
    elif elem == "0":
        result += 6
print(result)
