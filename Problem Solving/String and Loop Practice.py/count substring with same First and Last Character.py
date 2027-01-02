user_input = input("Enter The Consecutive String : ").lower().strip()
count = 0
list=[]
for i in user_input:
    count += 1
    if i in list:
        count += 1
    else:
        list.append(i)
print(count)