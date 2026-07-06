a,b,x,y = [int(i) for i in input("введите размер: ").split(" ")]
dyra_max = max(a,b)
dyra_min = min(a,b)
brick_max = max(x,y)
brick_min = min(x,y)
if dyra_max >= brick_max and dyra_min >= brick_min:
    print("Кирпич сможет пройти через дыру")
else:
    print("кирпич слишком большой чтобы пройти")