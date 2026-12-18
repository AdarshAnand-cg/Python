file = open("./demo.txt", "r", encoding="utf-8")
print(file.read())
print(file.closed)
file.close()
print(file.closed)

with open("./demo.txt", "a", encoding="utf-8") as file:
    file.write("\n Demon Slayer")
    file.write("\n Solo-Leveling")

