departments = {'Sales': ['Asha', 'Ravi'], 'Tech': ['Mina', 'Ravi']}
employees = {}

for department, names in departments.items():
    for name in names:
        if name in employees:
            employees[name] = employees[name] + ", " + department
        else:
            employees[name] = department

for name in sorted(employees):
    print(name + ": " + employees[name])


