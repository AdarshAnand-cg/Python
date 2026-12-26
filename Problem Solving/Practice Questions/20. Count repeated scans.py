user_input = input("Enter the barcode numbers scanned at a counter : ")
set = set()
count = 0 
for i in user_input:
    list.append(i)
for num in list:
    if num == i:
        count += 1
print(count)  