a, b, c, d = [int(input("Введите числа: ")) for i in range(4)]
a = a - c
allmoney = a
for i in range(b):
    allmoney += allmoney / d
permonth = (allmoney + c) / (b * 12)
overpayment = allmoney - a
print(
    "Ежемесячно:",
    round(permonth),
    "Наценка:",
    round(overpayment),
    "Сумма к оплате:",
    round(allmoney + c),
)
