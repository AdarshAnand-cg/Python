user_input = input("Enter Any Sentence : ").split()
highest = 0
lowest = int(user_input[0])
for i in user_input:
    if int(i) < lowest:
        lowest = i
print(f"Highest = {max(user_input)}\nLowest = {lowest}\nDifference = {int(max(user_input))-int(lowest)}")

