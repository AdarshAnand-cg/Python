# bird_name =["cuckoo", "Crow"," Peacock", "Flamingo", "Pigeon", "Parrot"]

# ##############################################################__METHODS OF LIST__##############################################################
# add1 = bird_name.append("Duck")
# print(add1,bird_name)

# inserting2 = bird_name.insert(2,"Swan")
# print(inserting2,bird_name)

# extending3 = bird_name.extend(["Spparow"])
# print(extending3,bird_name)

# removing4 = bird_name.remove("Swan")
# print(removing4,bird_name)

# pop5 = bird_name.pop()
# print(pop5,bird_name)
# pop5_2 = bird_name.pop(3)
# print(pop5_2,bird_name)

# del bird_name[1:2]
# print(bird_name) 

# print(bird_name.index("Duck"))

# print(bird_name.count("Pigeon"))
# a = [43,98,23,0,34,96,67,82]
# a.sort()
# print(a)
# print(bird_name)

# a.reverse()
# print(a)

# bird_name.clear()
# print(bird_name)
# #####################################################################################################################################

# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# matrix2 = [
#     [9, 8, 7],
#     [6, 5, 4],
#     [3, 2, 1]
# ]
# final = []

# for row in matrix:
#     for column in row:
#         if column == matrix[0][0]:
#             print(column,end="")
#         else:
#             print("," , column ,end= "")
#     print()

# for row in range(3):
#     for column in range(3):
#         final = matrix[row][column] + matrix2[row][column]
#         print(final,end=" ")
#     print()

# marks = [
#     [80, 75, 90],
#     [65, 85, 70],
#     [95, 90, 88]
# ]

# i = 0
# for row in marks:
#     total = 0
#     i += 1
#     for column in row:
        
#         total += column
#         average = total/3
#     print(f"Student {i} Average: {average:.2f}")
# print()

# count = 0
# for i in range(3):
#     subject = 0
#     count += 1
#     for j in range(3):
        
#         subject += marks[j][i]
#         average_subject = subject/3
#     print(f"Subject {count} Average: {average_subject:.2f}")

# mat = [
#     [1,  2,  3,  4],
#     [5,  6,  7,  8],
#     [9, 10, 11, 12]
# ]

# mat = [
#     [1,  2,  3,  4],
#     [5,  6,  7,  8],
#     [9, 10,  11, 12]
# ]

# rows = len(mat)
# cols = len(mat[0])

# for col in range(len(mat[0])):
#     if col % 2 == 0:
#         for row in range(len(mat)):
#                 print(mat[row][col], end="\t ")
#         print()
#     else:
#         for row in range(rows-1, -1, -1):
#             print(mat[row][col], end="\t ")
#         print()

# matrix2 = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# print(matrix2[0])
# print(matrix2[i][2])

# left = 0
# right = len(matrix2[0])
# top = 0
# bottom = len(matrix2)

# while left != right and top != bottom:
#     # for i in range(left,right):
#     #     print(matrix2[top][i] , end=", ")
#     for i in range(top,bottom):
#         top += 1
#         print(matrix2[top-1][2], end=", ")


