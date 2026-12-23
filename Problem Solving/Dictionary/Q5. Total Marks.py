# Store the marks of five subjects in a dictionary. Using values(), find the total, average, highest and lowest marks.
students = {
    "Maths":95,
    "Sanskrit":100,
    "Science":93,
    "Social Science":97,
    "English":85
}
total = count = 0
marks_list=[]
for marks in students.values():
    count += 1
    total += marks
    marks_list.append(marks)
print(f"Total Marks : {total}\nAverage Marks : {total/count}\nMaximum Marks : {max(marks_list)}\nLowest Marks : {min(marks_list)}")