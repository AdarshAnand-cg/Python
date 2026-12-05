#Set Assignment
#=============================Problem 1==============================
set1 = {4, 2, 4, 7}
print(set1)


#=============================Problem 2==============================
set2 = {1, 3, 5, 7}
target = 5

print(target in set2)


#=============================Problem 3==============================
set3 = {2, 4, 6}
set3.add(8)
print(set3)


#=============================Problem 4==============================
set4 = {10, 20, 30, 40}
if 20 in set4:
    set4.remove(20)

print(set4)


#=============================Problem 5==============================
colors = {"red","blue", "red", "green", "blue"}
print(len(colors))


#=============================Problem 6==============================
a = {1,2,3}
b = {3,4,5}

print(a.union(b))
print(a|b)


#=============================Problem 7==============================
a = {2,4,6,8}
b = {1,2,3,4}

print(a.intersection(b))
print(a & b)


#=============================Problem 8==============================
a = {1,2,3,4}
b = {3,4,5}

print(a.difference(b))
print(a - b)


#=============================Problem 9==============================
a = {1,2,3,4}
b = {3,4,5,6}

print(a.symmetric_difference(b))
print(a ^ b)


#=============================Problem 10==============================
set5 = {5,10,15,20}
value = [10,25]
for i in value:
    set5.discard(i)
print(set5)

#=============================Problem 11==============================
id_1 = {101,102,103,104,105}
id_2 = {103,104,105,106}

print(id_1 & id_2)


#=============================Problem 12==============================
a = {1,2,3,4}
b = {3,4,5,6}

print(a - b)
print(b - a)


#=============================Problem 13==============================
first = {"Asha", "Ben", "Dev"}
second = {"Ben", "Cara", "Dev", "Eli"}

unique = first | second

print(len(unique))


#=============================Problem 14==============================
required_skills = {"Python", "SQL", "Git"}
candidate_skill = {"Python", "Git", "HTML"}

missing_required_skills = required_skills - candidate_skill

print(missing_required_skills)


#=============================Problem 15==============================
a = {1,2,3,4}
b = {2,3,5}
c = {3,4,6}

result = a & b | b & c | c & a 

print(result - (a & b & c))
