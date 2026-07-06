a = input("Введите ваш логин: ")
b = int(input("Введите ваш пароль: "))
login = {"Логин": ["Messi"]}
password = {"Пароль": [12]}
if a == login and b == password:
    print("Добро пожаловать ")
else:
    print("Вы ввели неверные данные")
