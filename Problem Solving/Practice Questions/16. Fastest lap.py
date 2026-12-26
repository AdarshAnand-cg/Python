user_input = input("Enter Thelist of lap times in seconds : ").split()
count = 0
print(f"Fastest Lap : {min(user_input)}")
for i in user_input:
    if min(user_input) == i:
        count += 1
print("Count = ",count)