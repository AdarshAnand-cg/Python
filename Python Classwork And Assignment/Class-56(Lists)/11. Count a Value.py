length = int(input("Enter The Length of Numbers :"))
numbers  = list(map(int,input("Enter The Numbers:-").split()))
targetNumber = int(input("Enter The Number Whose Count You Want To Know : "))
print(numbers.count(targetNumber))
