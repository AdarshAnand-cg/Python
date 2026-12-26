user_input = input("Enter Any Word : ").lower()
character = input("Enter THe Character whose Count YOu Want : ").lower()
count = 0 
for i in user_input:
    if character ==  i:
        count += 1
print(f"Count = {count}")