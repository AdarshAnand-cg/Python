# Create a dictionary of products and prices. Accept a product name from the user and print its price using get(). Show Product not found if it is not available.
product_price___dict___ = {
    "laptop stand":250,
    "mouse":100,
    "laptop":63000,
    "phone":12000
}
product_name = input("Choose The Product Name from Following:-\n1.> Laptop Stand\n2.> Mouse\n3.> Laptop\n4.> Phone\nEnter Your Response : ").lower()

print("Price : ₹",end="")
print(product_price___dict___.get(product_name,"Product Not Found"))