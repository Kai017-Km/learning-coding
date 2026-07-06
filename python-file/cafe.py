a = {"Cake": 200, "Cola": 150, "Pizza": 450}
b = {"Shawerma": 270, "Tea": 90, "Pancake": 130}
c = {"Steak": 200, "Vine": 400, "Big Cake": 900}
check_a = c["Steak"] + b["Tea"] + a["Pizza"]
check_b = a["Cake"] + b["Shawerma"] + c["Big Cake"]
check_c = a["Cola"] + b["Pancake"] + c["Vine"]
na_chay = (check_a + check_b + check_c) / 100 * 15
all_check = check_a + check_b + check_c + na_chay
print("Счёт 1 гостя: ", check_a + (na_chay / 3))
print("Счёт 2 гостя: ", check_b + (na_chay / 3))
print("Счёт 3 гостя: ", check_c + (na_chay / 3))
print("На чай: ", na_chay)
print("Общий счёт: ", all_check + (na_chay / 3))
