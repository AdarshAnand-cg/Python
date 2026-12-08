A = {'a': int(input("Enter The Number : ")), 'b': int(input("Enter The Number : "))}
B = {'b': int(input("Enter The Number : ")), 'c': int(input("Enter The Number : "))}
A.update(B)
print(A)