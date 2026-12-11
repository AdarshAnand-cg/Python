file = open("./Hello.txt" , "r" , encoding="utf-8")
fruits = {}

for fruit in file.read()[1:-1].split():
    if fruit in fruits:
                fruits[fruit] += 1 
    else:
        fruits[fruit] = 1
file.close()
print(fruits)