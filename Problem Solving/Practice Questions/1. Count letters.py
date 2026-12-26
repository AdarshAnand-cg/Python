user_input = input("Enter Characters : ")
count = 0
for i in user_input:
    if i.isalpha():
        count += 1
print("Letters : ",count)