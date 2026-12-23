# Create a dictionary of five employees and their salaries. Use items() to print employees earning more than ₹40,000, and count them.
employees = {
    "Sumit Sir":100000,
    "Saurabh Sir":90000,
    "Rajesh Sir":20000,
    "Nikhil Sir":100000,
    "Harsh Sir":0
}
count = total = 0
for i,j in employees.items():
    if j>40000:
        print(i,"=>",j)
        count += 1
        total += j
print("Count :",count)
print("Total : ",total)
    
