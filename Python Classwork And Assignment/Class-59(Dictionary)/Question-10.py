words = input("Enter the words separated by spaces: ").split()
a = {}
for i in words:
    a[i] = words.count(i)
print(a)
