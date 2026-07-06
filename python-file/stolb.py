a = int(input("Введите ваше число "))
counter = 1
limit = 7
while counter != a + 1:
    if limit == 0:
        print()
        limit = 7
    print(counter, end=" ")
    counter += 1
    limit -= 1
