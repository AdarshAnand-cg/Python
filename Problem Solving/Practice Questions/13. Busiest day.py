user_input = input("Enter The Number Of Visitor for Each Day : ").split()
count = 0
print(f"Most Visitors : {max(user_input)}")
for i in user_input:
    if max(user_input) == i:
        count += 1
print("Days = ",count)