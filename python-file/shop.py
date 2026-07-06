products = {
    "apple": {"kg": 50, "price": 60},
    "cabbage": {"kg": 20, "price": 20},
    "meat": {"kg": 2, "price": 600},
}
man = input("Введите ваш продукт: ")
man1 = int(input("Введите количество продукта: "))
result = 0

# if products.get(man) is not None:
#     result = products[man]["price"] * man1
#     print(result, "сомов будет стоить ваша покупка")
# else:
#     print("we dont have these products")
for key in products.keys():
    if man.startswith(key) or man.endswith(key):
        if products.get(man) is not None:
            result = products[man]["price"] * man1
            print(result, "сомов будет стоить ваша покупка")
    else:
        print("we dont these products")
