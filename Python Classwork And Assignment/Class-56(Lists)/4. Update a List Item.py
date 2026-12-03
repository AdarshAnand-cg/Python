count = int(input("Enter The Count Of Numbers:-"))
numbers = list(map(int,input("Enter The Numbers :- ").split()))
replacePosition = int(input("Enter The Index Where You Want The Replacing :-"))
replaceValue = int(input("Enter The Value You Want To Replace with Previous One:-"))

numbers[replacePosition] = replaceValue
print(numbers)