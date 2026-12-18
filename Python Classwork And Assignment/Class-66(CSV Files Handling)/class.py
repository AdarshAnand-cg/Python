import csv
count = 0
with open('students.csv', "r", encoding  = "utf-8", newline="") as file:
    reader = csv.DictReader(file)   #DictReader is used to convert the csv file into dictionary by taking the first row as key for the dictonary and rest is considered as value for the particular key

    for row in reader:
        count += 1
        print(f"{count}.> {row['Name']} => {row['Marks']}")

with open("students2.csv", "w", encoding="utf-8", newline="") as file2:
    writer = csv.writer(file2)
    writer.writerows([['name','class'],['Raman','12th']])
{
    "name" : "Ravi",
    "class" : "12th"
}

import csv

total = 0
count = 0
with open('students.csv', 'r', encoding='utf-8', newline='') as file:
    reader = csv.DictReader(file)
    for row in reader:
        import csv
total = 0
count = 0
with open('students.csv', 'r', encoding='utf-8', newline='') as file:
    reader = csv.DictReader(file)
    print(f"The Names Who Scores Over 80 are :")
    for row in reader:
        count += 1
        marks = int(row['Marks'])
        total += marks
        if marks >= 80:
            print(f"| {row['Name']}",end=" |")
    print()

print(f"Total Marks : {total}")
if count > 0:
    print(f"Average Marks : {(total/count)}")
else:
    print("There Isn't Any Student Data available")


import csv
with open("students2.csv", "w", encoding="utf-8",newline='') as file4:
    writer = csv.writer(file4)
    writer.writerows([['name', 'marks'],['Adarsh Anand', '98'],['Ravi Bhushan','99'],['Uttam Anand','95'],['Grishm Kumar', '89'],['Krishna', '94']])

with open("students2.csv", "r",encoding="utf-8") as file5:
    reader = csv.DictReader(file5)
    for elements in reader:
        print(elements["name"])

