a = int(input("Введите свой рейтинг: "))
b = int(input("Введите свой рейтинг: "))
c = input("Введите победителя: ").lower()
winner = c[-1]
result = 0
if c == "winner is a" and abs(a - b) < 5000:
    result = result + 7000
elif c == "winner is b" and abs(a - b) < 5000:
    result = result + 7000
elif abs(a - b) >= 5000:
    if a > b and c == "winner is a":
        result = result + 3000
    elif a > b and c == "winner is b":
        result += 10000
    elif a < b and c == "winner is a":
        result += 10000
    elif a < b and c == "winner is b":
        result += 3000
print("Победил игрок {} и он получает:".format(
    winner.upper()), result, "рейтинга.")
if c == "winner is a":
    print("игрок {} проиграл и он теряет".format("b".upper()), result, "очков")
elif c == "winner is b":
    print("игрок {} проиграл и он теряет".format("a".upper()), result, "очков")
