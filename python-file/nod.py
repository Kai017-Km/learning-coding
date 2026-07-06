a = int(input("ВВедите первое число: "))
b = int(input("ВВедите второе число: "))
def nod(a,b):
    if b == 0:
        return a
    return nod(b, a%b)
print(nod(a,b))
