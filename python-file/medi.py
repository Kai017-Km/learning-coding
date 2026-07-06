# a = [int(i) for i in range(1,101)]
# result  = 0
# for i in range(len(a)):
#     if i <= 10:
#         result = i+0
#     else:
#         result = i+i
# print(result)
# # dollar = 1000000
# # dollar_potom = 0.01
# # day = 30
# # while dollar_potom <= dollar:

# #     dollar_potom = dollar_potom * 2
# #     day = day + 30
# #     print(day / 365)
a = int(input("Mass: "))
b = int(input("amount"))
result = a
for i in range(b - 1):
    print(result)
    a *= 2
    result += a
print(result)