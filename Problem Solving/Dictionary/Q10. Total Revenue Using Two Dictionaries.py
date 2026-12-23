price = {"Pen": 10, "Notebook": 50, "Bag": 700, "Bottle": 250}
quantity_sold = {"Pen": 120, "Notebook": 45, "Bag": 8, "Bottle": 20}
total = 0
for name,i in price.items():
    for j in quantity_sold.values():
        print(f"{name} => {i*j}")
        total += i*j
print(f"₹{total}")


