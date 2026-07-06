from random import randint
a = [randint(0,100) for i in range(20)]
print(a)
x = int(input("Введите число: "))
y = int(input("Введите число: "))
result = a[x:y+1]
print(result[::-1])