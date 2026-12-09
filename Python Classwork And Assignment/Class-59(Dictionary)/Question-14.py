beverages = {'tea': 40, 'coffee': 80, 'juice': 60, 'water': 20}
limit = int(input("Enter The Limit : "))
for key,value in beverages.items():
    if value >= limit:
        print(key)