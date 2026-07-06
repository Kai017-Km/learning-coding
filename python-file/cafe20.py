n = int(input("Введите количество гостей: "))
meal = [[int(i) for i in input("Введите цены блюд: ").split(" ")] for j in range(n)]
total = 0
for i in range(len(meal)):
    curr_total = 0
    for j in range(len(meal[i])):
        total += meal[i][j]
        curr_total += meal[i][j]
    meal[i] = curr_total

tip = total * 0.15 / 3
for i in range(len(meal)):
    print(i + 1, "гость платит", meal[i] + tip, "сомов")
