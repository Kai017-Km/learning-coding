# operand1 = int(input("Введите первое число: "))
# operator = input("Введите оператор действия: ")
# operand2 = int(input("Введите второе число: "))
# result = operand1

# while True:
#     if operator == "+":
#         result += operand2
#     elif operator == "-":
#         result -= operand2
#     elif operator == "/":
#         result /= operand2
#     elif operator == "*":
#         result *= operand2
#     elif operator == "%":
#         result = result / 100 * operand2
#     if result.is_integer():
#         print(int(result))
#     else:
#         print(result)
#     operator = input("Введите оператор действия: ")
#     if operator.lower() == "выход":
#         break
#     operand2 = int(input("Введите второе число: "))
words = [i for i in input("Введите слова: ").split(" ")]
prefix = 'ста'
print(words)
result = []
for item in words:
    if item.startswith(prefix):
        result.append(item)
result = sorted(result)
print(result)
