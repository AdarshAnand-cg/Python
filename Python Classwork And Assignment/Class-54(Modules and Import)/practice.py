# # # # from math import sqrt,factorial,pi, pow
# # # # marks = [12, 12, 34, 76, 45, 98, 23 ]
# # # # from statistics import mean
# # # # print(mean(marks))
# # # # print(sqrt(144))
# # # # print(pi)
# # # # print(factorial(5))
# # # # print(pow(pi, pi))
# # # # print(factorial(7))

# import random

# number = random.randint(1, 100)
# attempts = 0

# while True:
#     user_num = int(input("Choose Any Number from 1 to 100:- "))
#     attempts += 1
#     diff = abs(user_num - number)

#     if diff == 0:
#         print("Congrats! You Found The Number")
#         print(f"The Answer is :- {number} in {attempts} Attempts")
#         break
#     elif 30 < diff <= 100:
#         print("You Are Far Away From Answer")
#     elif 20 < diff <= 30:
#         print("You Are A Little Closer But Still Far Away")
#     elif 10 < diff <= 20:
#         print("You Come closer to the answer but try some more closer numbers")
#     elif 5 < diff <= 10:
#         print("You are on the way to Find the Answer. Try Some More Closer number")
#     elif 0 < diff <= 5:
#         print("You Are Very Very Close To the Answer")
#     else:
#         print("Out of range! Please choose a number between 1 and 100.")

        
# import random
# contestants = ["Mohit", "Abhay", "Praveen", "Ojasva", "Dhairy", "Pal", "Adarsh", "Amit"]
# winner = random.choice(contestants)
# print(f"The Winner of this Contest is :-{winner}")

# import datetime,calendar
# today = datetime.datetime.today()
# print(calendar.month(0,1),calendar.month(2026,11))
# print(today)

print("Main File",__name__)