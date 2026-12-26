user_input = set(input("Enter Seat Number : "))
check_seat_number = int(input("Enter The Seat Number : "))
for i in user_input:
    if i == check_seat_number:
        print("Booked")
    else:
        print("Not Booked Yet")
        