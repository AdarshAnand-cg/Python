age = int(input("Enter Your Age : "))
marks = int(input("Enter Your Marks : "))
family_income = int(input("Enter Your Family Income : "))
attendance_percentage = int(input("Enter Your Attendence Percentage : "))

if 18 <= age <= 25 and 85 <= marks <= 100 and 75 <= attendance_percentage <= 100 and 0 <= family_income <= 30000:
    print("Scholarship Approved")
elif age > 120 or age < 0:
    print("Invalid Age")
elif marks < 0 or marks > 100 or attendance_percentage < 0 or attendance_percentage > 100:
    print("Invalid Input of Marks/Attendence")
elif family_income < 0:
    print("Invalid Input Of FAmily Income")
else:
    print(f"Oops!\nYour Scholarship is Denied")