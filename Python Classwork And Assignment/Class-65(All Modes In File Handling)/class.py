# with open("file1.md" ,"w+" ,encoding="utf-8") as file:
#     print(file.write("""***Code***
#     ```python 
#     x = 10
#     y = 20

#     print(x * y)
#     print(x + y)
#     print(str(x) + str(y))
#     ```
#     Output
#     ```
#     200
#     30
#     1020
#     ```


#     ```python
#     length = 0
#     k = ["Hello","Everyone"]
#     for i in k:
#         length += len(i)
#     print(length)
#     ```
#     Output
#     ```
#     13
#     ```
#     |Anime | Rating |
#     |---|---|
#     |`Naruto`|7.5|
#     |`Attack On Titan`|9.11|
#     |||

#     """))
#     file.seek(0)
#     print(file.read())
#     text = file.read()
# print(text.splitlines())

with open("file2.txt", "r+", encoding="utf8") as file2:
    print(file2.readlines())
    file2.write("Hello Everyone. I wish I were a Bird. Ohh My Goddd")
    file2.seek(0)
    text2 = file2.read()
print(text2.splitlines())