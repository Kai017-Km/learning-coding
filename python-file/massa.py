a = input("ВВедите  продукт: ")
b = float(input("Введите килограмм: "))
s = float(input("введите цену за килограмм: "))
result = 0
if a == "Мясо":
    result = b * s
elif a == "Картошка":
    result = b * s
elif a == "Морковь":
    result = b * s
print(result)
