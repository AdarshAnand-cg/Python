user_input = input("Enter Any Sentence : ")
count_upper = count_lower = 0
for i in user_input:
    if i.isalpha():
        if i.isupper():
            count_upper += 1
        if i.islower():
            count_lower += 1
print(f"Uppercase = {count_upper}\nLowercase = {count_lower}")