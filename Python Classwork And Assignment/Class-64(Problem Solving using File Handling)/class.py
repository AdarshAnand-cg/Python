subjects,total,mark = ["Maths","Science", "Social Science", "English", "Sanskrit", "IT"],0,[]
for k in subjects:
    marks = int(input(f"Enter Your Marks in {k} : "))
    mark.append(marks)
    with open("./data.txt" , "a", encoding="utf-8") as fole:
        fole.write(f"{k} => {marks}\n")
a = mark.remove(min(mark))
for i in mark:total += i
with open("./data.txt" , "a", encoding="utf-8") as file:
    file.write(f"\nThe Total Marks : {str(total)}\nPercentage : {str(int(total*100)/500)}")