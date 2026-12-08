items = {'book': int(input("Enter The Book Price : ")), 'pen': int(input("Enter The Pen Price : ")), 'bag': int(input("Enter The Bag Price : "))}
total = 0
for value in items.values():
    total += value
print(total)