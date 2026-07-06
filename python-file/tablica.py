n = int(input("введите кол-во команд: "))
table = {}
for i in range(n):
    team = input("введите команду: ")
    win, tie, lose = [int(i) for i in input("Введите числа: ").split(" ")]
    points = win * 3 + tie * 1
    table[team] = points
tokaev = sorted(table.values(), reverse=True)
new_table = {}
for i in tokaev:
    for k in table.keys():
        if table[k] == i:
            new_table[k] = table[k]
index = 1
for key, val in new_table.items():
    print(str(index) + ".", key, val)
    index += 1
