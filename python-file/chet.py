n = int(input("Number: "))
def is_even(n):
    if n < 1:
        return "Checking finish"
    if n % 2 != 0:
        print(n, "нечетное")
    if n % 2 == 0:
        print(n, " is even")
    return is_even(n - 1)
print(is_even(n))
