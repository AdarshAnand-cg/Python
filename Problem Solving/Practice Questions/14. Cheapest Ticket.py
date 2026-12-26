user_input = input("Enter The Ticket Prices : ").split()
count = 0
print(f"Lowest Price : {min(user_input)}")
for i in user_input:
    if min(user_input) == i:
        count += 1
print("Tickets = ",count)