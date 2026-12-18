# Question- 1
import csv

with open("./students.csv", "r",encoding="utf-8", newline='') as file1:
    stats1 = csv.DictReader(file1)
    for row in stats1:
        print(row['name'],":",row['marks'])

# Question-2
with open("./products.csv", "w", encoding="utf-8", newline="") as file2:
    stats2 = csv.writer(file2)
    stats2.writerows([["name","price"],["Pen", 10], ["Notebook", 50], ["Pencil", 5]])

# Question-3
with open("./employees.csv" , "a+", encoding="utf-8",newline="") as file3:
    stats3 = csv.writer(file3)
    stats3.writerow([103,"Amit"])

# Question-4
import json

with open('student.json', 'r', encoding='utf-8') as file4:
    students4 = json.load(file4)
print("Name: ",students4['name'])
print("Age: ",students4['age'])
print("Course: ",students4['course'])

# Question-5
profile = {"name": "Ravi", "skills": ["Python", "Git"], "active": True}
with open("profile.json", "w", encoding="utf-8") as file5:
    json.dump(profile,file5,indent=4,ensure_ascii=False)

# Question-6
with open("./marks.csv", "r", encoding="utf-8", newline='') as file6:
    total = 0
    stats6 = csv.DictReader(file6)
    for i in stats6:
        total += int(i['marks'])
print("Total : ",total)
print("Average :",total/3)

# Question-7
with open("./student.csv", "r", encoding="utf-8") as file7:
    with open("passed.csv", "w", encoding="utf-8", newline="") as passed7:

        stats7 = csv.DictReader(file7)
        writer = csv.writer(passed7)
        writer.writerow(["name", "marks"])
        for i in stats7:
            if int(i["marks"]) < 40:
                continue
            writer.writerow([i["name"], i["marks"]])

# Question-8
user_input = input("Enter The Input : ")
with open("./products.csv", "r", encoding="utf-8") as file8:
    stats8 = csv.DictReader(file8)
    for i in stats8:
        if i["name"].lower() == user_input.lower():
            print(f"{i["name"]}: {i['price']}")

# Question-9
import json
with open("./students.json", "r", encoding="utf-8") as file9:
    marks9 = []
    stats = json.load(file9)
    for i in stats:
        marks9.append(i["marks"])
highest = max(marks9)
for i in stats:
    if int(i['marks'])>=highest:
        print(f"{i["name"]}: {i["marks"]}")

# Question-10
id = int(input("Enter The ID : "))
quantity = int(input("Enter The Quantity : "))
with open("./inventory.json", "r", encoding="utf-8") as file10:
    stats10 = json.load(file10)
    for i in stats10:
        if id == i["id"]:
            i["quantity"] = quantity

with open("./inventory.json","w",encoding="utf-8") as output10:
    json.dump(stats10,output10,indent=4,ensure_ascii=False)

# Question-11
import csv
import json
students = []
with open("students.csv", "r", encoding="utf-8") as file11:
    stats11 = csv.DictReader(file11)
    for i in stats11:
        students.append({
        "name" : i["name"],
        "marks" : int(i["marks"])
        })
    with open("students.json", "w", encoding="utf-8") as file11:
        json.dump(students, file11, indent=4)

# Question-12
import json
import csv

with open("employee.json","r",encoding="utf-8") as file12:
    stats12 = json.load(file12)
# print(stats12)
with open("employee.csv", "w",encoding="utf-8",newline="") as file12:
    writer = csv.writer(file12)
    header = []
    for i in stats12[0].keys():
        header.append(i)
    writer.writerow(header)
    for i in stats12:
        writer.writerow([i["id"],i["name"],i["department"]])

# Question-13
import csv
import json
student13 = {}
total = salary = 0
with open("employee13.csv", "r", encoding="utf-8" ,newline="") as file13:
        stats13 = csv.DictReader(file13)
        for i in stats13:
                department = i["department"]
                salary += int(i["salary"])
                if department not in student13:
                        student13[department] = {"count": 1, "total_salary": 0}
                else:
                        student13[department]["count"] += 1
                        student13[department]["total_salary"] += salary
        with open("./summary.json" , "w",encoding="utf-8") as summary13:
                json.dump(student13,summary13,indent=4)

# Question-14
import csv
import json
with open("result.json", "r", encoding="utf-8") as file14:
      stats14 = json.load(file14)
with open("report.csv", "w", encoding="utf-8", newline="") as file14:
      writer14 = csv.writer(file14)
      writer14.writerow(["name","total","average","result"])
      for j in stats14:
        totals = averages = 0
        totals += int(j["marks"]["Python"])+int(j["marks"]["Git"])
        if j["marks"]["Python"] < 40 or j["marks"]["Git"] < 40 :
             result = "Fail"
        else:
             result = "Pass"
        writer14.writerow([j["name"] ,(int(j["marks"]["Python"]) +int(j["marks"]["Git"])),(int(j["marks"]["Python"]) +int(j["marks"]["Git"]))/2,result])


# Question-15

import json, csv
student15 = {}
total_revenue = 0
with open("products.json", "r", encoding="utf-8") as file15A:
     reader15_1 = json.load(file15A)
with open("sales.csv", "r", encoding="utf-8") as file15B:
     reader15_2 = csv.DictReader(file15B)
     for i in reader15_2:
          products_id = i["product_id"]
          quantity = int(i["quantity"])
          name = reader15_1[products_id]["name"]
          price = reader15_1[products_id]["price"]
          if products_id not in student15:
               student15[products_id] = {"name": name,"quantity_sold": 0,"revenue": 0}
          student15[products_id]["quantity_sold"] += quantity
          revenue = quantity * price
          student15[products_id]["revenue"] += revenue
          total_revenue += revenue
final_report = {"products": student15,"total_revenue": total_revenue}

with open("sales_report.json", "w", encoding="utf-8") as result15:
    json.dump(final_report, result15, indent=1)
