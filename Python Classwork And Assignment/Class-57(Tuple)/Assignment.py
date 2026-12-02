# ==========================================================================
#           PRACTICE QUESTION
# ==========================================================================

#--------------------------Question :- 1 ------------------------------------
tuple1 = (10, 20, 30, 40, 50)
print(tuple1)

#--------------------------Question :- 2 ------------------------------------
tuple2 = ("Adarsh Anand", 18, "Muzaffarpur")
print(tuple2)

#--------------------------Question :- 3 ------------------------------------
tuple3 = ("Apple", "Banana", "Cherry", "Dragon Fruit", "Eggfruit", "Fig")
print(tuple3[0],tuple3[2],tuple3[5])

#--------------------------Question :- 4 ------------------------------------
tuple4 = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
print(tuple4[2:6])

#--------------------------Question :- 5 ------------------------------------
tuple5 = (1, 2, 3, 4, 5, 6, 7, 8)
print(tuple5[::-1])

#--------------------------Question :- 6 ------------------------------------
tuple6_1 = ("Saitama", "Sonic", "King", "Fubuki", "Atomic Samurai")
tuple6_2 = ("Goku", "Freiza", "Gohan", "Zeno", "Vegeta")
print(tuple6_1 + tuple6_2)

#--------------------------Question :- 7 ------------------------------------
tuple7 = (10, 20 ,30)
print(tuple7*3)


#--------------------------Question :- 8 ------------------------------------
tuple8 = (10,20, 30, 40, 50, 60, 70, 80)
print("50" in tuple8)

#--------------------------Question :- 9 ------------------------------------
tuple9 = (10, 12, 46, 10, 34, 17, 32 , 10)
print(tuple9.count(10))

#--------------------------Question :- 10 ------------------------------------
tuple10 = (10, 12, 46, 10, 34, 17, 32 , 10, 50, 60, 70, 3, 4, 5, 6, 7, 8)
print(min(tuple10))
print(max(tuple10))
print(sum(tuple10))

#--------------------------Question :- 11 ------------------------------------
tuple11 = ("Adarsh", "Anand", 18, 2008, "Boy", "Student")
for i in tuple11:
    if i == tuple11[0]:
        print(i,end="")
    else:
        print(",",i,end="")
print()
#--------------------------Question :- 12 ------------------------------------
tuple12 = (29,)
print(type(tuple12))

#--------------------------Question :- 13 ------------------------------------
# tuple13 = (12, 34, 56, 34, 98, 12, 91)
# tuple13.append(12)
# print(tuple13)
# # It Gives AttributeError

#--------------------------Question :- 14 ------------------------------------
tuple14 = ("Adarsh", 18, 97)
variable14_1,variable14_2,variable14_3 = tuple14
print(variable14_1,variable14_2,variable14_3)

#--------------------------Question :- 15 ------------------------------------
variable15_1 = 18
variable15_2 = 93
variable15_1, variable15_2 = variable15_2, variable15_1

print(variable15_1)  
print(variable15_2)  




