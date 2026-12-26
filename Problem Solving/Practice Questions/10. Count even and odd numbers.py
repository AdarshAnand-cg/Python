user_input = input("Enter Any Sentence : ").split()
count_even = count_odd = 0 
for i in user_input:
    if int(i) % 2 == 0:
        count_even += 1
    else:
        count_odd += 1
print(f"Even = {count_even}\nOdd = {count_odd}")
