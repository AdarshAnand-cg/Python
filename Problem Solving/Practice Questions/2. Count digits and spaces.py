user_input = input("Enter Characters : ")
count_digit = count_space = 0
for i in user_input:
    if i.isnumeric():
        count_digit += 1
    if i.isspace():
        count_space += 1
print(f"Digits = {count_digit}\nSpaces = {count_space}")