a = int(input("Введите текущее время: "))
b = int(input("Введите когда разбудить вас: "))
gap = 24
result = 0
if gap - (a - b) > 24:
    result = abs(a - b)
elif gap - (a - b) <= 24:
    result = gap - (a - b)
print(result)
