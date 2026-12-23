students = {
    "Aisha": {"Maths": 85, "Science": 96, "English": 78},
    "Rahul": {"Maths": 62, "Science": 58, "English": 70},
    "Meena": {"Maths": 95, "Science": 92, "English": 98}
}
 
for student,data in students.items():
    total = count = 0
    for subjects,marks in data.items():
        count += 1
        total +=  marks
    print(f"Student Name : {student}\n\tTotal Score : {total}\n\tPercentage : {total/count:.2f}%")


        