count = int(input("Enter The count of The Numbetr You Want To Type: "))
numbers  = list(map(int,input("Enter The Numbers:-").split()))
print(numbers[::2])
