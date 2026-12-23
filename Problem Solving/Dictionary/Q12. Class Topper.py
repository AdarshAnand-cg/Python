# Using the students dictionary from Q11, find the student with the highest total marks.

students = {
    "Aisha": {"Maths": 85, "Science": 96, "English": 78},
    "Rahul": {"Maths": 62, "Science": 58, "English": 70},
    "Meena": {"Maths": 95, "Science": 92, "English": 98}
}

# for student,data in students.items():
#     total =  0
#     total_marks = []
#     name = []
#     for subjects,marks in data.items():
#         total +=  marks
#         total_marks.append(total)
    
# print(f"Topper Name : {student}\nTopper Score : {max(total_marks)}")

# students = {
#     "Aisha": {"Maths": 85, "Science": 96, "English": 78},
#     "Rahul": {"Maths": 62, "Science": 58, "English": 70},
#     "Meena": {"Maths": 95, "Science": 92, "English": 98}
# }

highest_score = 0
topper_name = ""

for student, data in students.items():
    total = 0
    for subject, marks in data.items():
        total += marks

    if total > highest_score:
        highest_score = total
        topper_name = student

print(f"Topper Name : {topper_name}")
print(f"Topper Score : {highest_score}")
