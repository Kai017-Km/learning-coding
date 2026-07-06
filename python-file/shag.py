from random import randint
n = int(input("Введите колчество Элементов: "))
a = [randint(0,100) for i in range(n)]
index = -1
result = []
print(a)
for i in range(len(a)):
    result.append(a[index])
    index += 1
print(result)