# Given fruits = {"Apple": 120, "Banana": 50, "Mango": 90}, accept a fruit name and check it using keys(). Then accept a price and check it using values().
fruits = {"Apple": 120, "Banana": 50, "Mango": 90}


fruit_name = input("Enter a fruit name: ").strip().capitalize()
if fruit_name in fruits.keys():
  print(f"{fruit_name} is available.")
else:
  print(f"{fruit_name} is not available.")
price = int(input("Enter a price: "))
if price in fruits.values():
  print(f"A fruit with price {price} exists.")
else:
  print(f"No fruit found with price {price}.")


        
