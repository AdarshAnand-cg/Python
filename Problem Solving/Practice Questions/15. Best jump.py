user_input = input("Enter The list of jump distances  : ").split()
count = 0
print(f"Longest Jump : {max(user_input)}")
for i in user_input:
    if max(user_input) == i:
        count += 1
print("Days = ",count)