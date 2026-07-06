from random import *
from tkinter import *

size = 600
tk = Tk()
diapazon = 0
my_canvas = Canvas(tk, width=size, height=size)
my_canvas.pack()
while diapazon < 10000:
    color = choice(["black", "red", "green", "yellow"])
    x1 = randint(0, size)
    y1 = randint(0, size)
    d = randint(0, size / 5)
    d = d * (-1) ** randint(1, 2)
    d = 150
    thickness = randint(1, 6)
    my_canvas.create_line(x1, y1, x1 + d, y1 + d, fill=color, width=thickness)
    tk.update()
    diapazon += 1
a = [1, 1, 2, 3, 4, 5, 89, 6, 7, 9]
b = [1, 3, 5, 9, 4, 55, 17, 82, 6]
result = []
for elem in a:
    if elem in b:
        result.append(elem)
print(result)

# d = [1, 9, 8, 4, 5, 6]
# d = ['black', 'red', 'green', 'yellow']
# d.sort()
# # d.sort(reverse=True)
# print(d)
# dict_a = {1: 23}
# dict_b = {11: "meder"}
# dict_c = {12: "Z"}
# result = {dict_a[1], dict_b[11], dict_c[12]}
# print(result)
# my_dict = {'a': 500, 'b': 5874, 'c': 560, 'd': 400, 'e': 5874, 'f': 20}
# result = sorted(my_dict, key=my_dict.get, reverse=True)[:3]
# # result = sorted(my_dict, key=my_dict.get, reverse=True)[:3]
# print(result)
# man_united = 4
# man_city = 1
# vicory_goal = 0
# if man_united < man_city:
#     vicory_goal = man_united + 1
# else:
#     vicory_goal = man_city + 1
# print(vicory_goal)


# a = [str(i) for i in range(1, 101)]
# # Метод 1
# for i in range(len(a)):
#     summa = 0
#     # for j in range(len(a[i])):
#     #     summa += int(a[i][j])
#     # print(a[i], "-", summa)
#     print(a[i])


# # Метод 2
# for elem in a:
#     digitList = [int(x) for x in list(elem)]
#     print(elem, "-", sum(digitList))
# a = [int(i) for i in range(1, 41)]
# print(a)
# summa = 0
# schet = 0
# tempList = []
# for elem in a:
#     summa += elem
#     schet += 1
#     tempList.append(elem)
#     if schet == 4:
#         print(summa, "-", tempList)
#         summa = 0
#         schet = 0
#         tempList.clear()
# print(tempList)
# x1 = int(input("Введите число: "))
# y1 = int(input("введите число: "))
# x2 = int(input("введите число: "))
# y2 = int(input("введите число: "))
# x1, y1 = [int(i) for i in input("Введите начальную позицию: ").split(" ")]
# x2, y2 = [int(i) for i in input("Введите конеч-ю поз-ю: ").split(" ")]
# if abs(x1 - x2) == 2 and abs(y1 - y2) == 1:
#     print("Ход возможен")
# else:
#     print("Ход Невозможен")


# x = [i for i in input("Введите конеч-ю поз-ю: ").split(" ")]
# for i in range(len(x)):
#     x.sort()
#     print(x[i].title())

# a = input("Введите текст: ")
# a = a.replace(' ', '')
# slovo1 = a[:(len(a) // 2)]
# slovo2 = a[(len(a) // 2):]
# slovo1 = slovo1[::-1]
# slovo2 = ''.join(reversed(slovo2))
# slovo3 = slovo1 + slovo2
# print(slovo3)

# a = [[1], [2, 3], [4, 5, 6], [7, 8, 9, 10]]
# for i in range(len(a)):
#     for j in range(len(a[i])):
#         print(a[i][j], end=' ')
#     print()
