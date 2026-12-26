menu = {
    "Pizza": 150,
    "Burger": 100,
    "Pasta": 120,
    "Coffee": 50
}

order = {}



while True:

    print("----- MENU -----")

    for dish, price in menu.items():
        print(dish, ":", price)

    print("-----------------")

    dish = input("Enter dish name (or done): ")

    if dish == "done":
        break

    quantity = int(input("Enter quantity: "))

    price = menu.get(dish)
    if price is not None:
        order[dish] = quantity
    else:
        print("Dish not available!")
print("\n----- BILL -----")

total = 0

for dish, quantity in order.items():
    price = menu.get(dish)
    amount = price * quantity
    
    print(dish, ":", amount)
    total = total + amount

print("Grand Total:", total)
order.clear()
print("Order after clear:", order)