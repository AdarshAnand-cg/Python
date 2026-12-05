#Tuple Assignment
#===================================Problem 1=============================
tup1 = (4,7,9)
print(tup1)


#===================================Problem 2=============================
colors = tuple(input("Enter Colors name:- ").split())
print(colors[0])
print(colors[-1])


#===================================Problem 3=============================
num = tuple(map(int,input("enter multiple number:- ").split()))
print(len(num))


#===================================Problem 4=============================
fruits = tuple(input("Enter fruits name:- ").lower().split())
print("mango" in fruits)


#===================================Problem 5=============================
numbers = tuple(map(int,input("enter any six number:- ").split()))
print(numbers[1:4])


#===================================Problem 6=============================
tuple1 = tuple(map(int,input("enter multiple number for First Tuple:- ").split()))
tuple2 = tuple(map(int,input("enter multiple number for Second Tuple:- ").split()))

print(tuple1+tuple2)


#===================================Problem 7=============================
tuple3 = tuple(input("Enter elements for tuple:- ").split())
num = int(input("Enter a number for repeat the tuple that many times:- "))

print(tuple3 * num)

#===================================Problem 8=============================
numbers = tuple(map(int,input("Enter multiple numbers:- ").split()))
target = int(input("Enter a target number to find how many times that number appears in given tuple:- "))

print(numbers.count(target))


#===================================Problem 9=============================
numbers = tuple(map(int,input("Enter multiple numbers:- ").split()))
print(min(numbers))
print(max(numbers))
print(sum(numbers))


#===================================Problem 10=============================
name = input("Enter your name:- ").capitalize()
age = int(input("Enter your age:- "))
city = input("Enter your city name:- ").capitalize()

details = name , age , city

for i in details:
    print(i)

#===================================Problem 11=============================
numbers = tuple(map(int,input("Enter multiple numbers:- ").split()))

print(numbers[::-1])


#===================================Problem 12=============================
numbers = tuple(map(int,input("Enter multiple numbers:- ").split()))

a, *b, c = numbers

print(a)
print(b)
print(c)

#===================================Problem 13=============================
numbers = tuple(map(int,input("Enter multiple numbers:- ").split()))
num = int(input("Enter a number from a tuple to find it's index:- "))

print(numbers.index(num))


#===================================Problem 14=============================
numbers = tuple(map(int,input("Enter multiple numbers:- ").split()))
s_tup = tuple(map(int, input("Enter any number to add in first tuple:- ").split()))

new = numbers + s_tup
print(new)


#===================================Problem 15=============================
num1 = int(input("Enter first number:- "))
num2 = int(input("Enter second number:- "))

num1 , num2 = num2 ,num1

print(num1)
print(num2)