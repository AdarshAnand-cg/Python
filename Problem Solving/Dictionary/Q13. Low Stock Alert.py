# 1. Create a dictionary of products and their stock quantities
inventory = {
    "Laptop": 15,
    "Mouse": 6,
    "Keyboard": 22,
    "Monitor": 8,
    "USB Cable": 4
}

print("Products with low stock (below 10):")
for product, quantity in inventory.items():
    if quantity < 10:
        print(f"🔳 {product}: {quantity}")

total_stock = sum(inventory.values())
print(f"\nTotal stock across all products: {total_stock}")


