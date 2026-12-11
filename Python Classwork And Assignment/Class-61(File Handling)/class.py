file = open("./demo.txt", "r", encoding="utf-8")
print(file.read())
print(file.closed)
file.close()
print(file.closed)

