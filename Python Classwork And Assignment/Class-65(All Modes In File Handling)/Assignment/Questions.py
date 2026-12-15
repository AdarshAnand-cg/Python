# Question-1
with open("students.txt", "w", encoding="utf-8") as file1:
    file1.write("Rahul")

# Question-2
with open("message.txt", "r", encoding="utf-8") as file2:
    print(file2.read())

# Question-3
with open("subjects.txt", "r", encoding="utf-8") as file3:
    print(file3.readline(), end="")
    print(file3.readline(), end="")

# Question-4
with open("colors.txt", "r", encoding="utf-8") as file4:
    print(file4.readlines())

# Question-5
with open("students.txt", "a", encoding="utf-8") as file5:
    file5.write("\nAmit")

# Question-6
count6 = 0
with open("notes.txt", "r", encoding="utf-8") as file6:
    for line in file6:
        count6 += 1
print(f"Total lines: {count6}")

# Question-7
with open("story.txt", "r", encoding="utf-8") as file7:
    text = file7.read()
    words = text.split()
    print(f"Total words: {len(words)}")

# Question-8
total = 0
count = 0
with open("marks.txt", "r", encoding="utf-8") as file8:
    for line in file8:
        if line.strip() != "":
            total += int(line)
            count += 1

if count == 0:
    print("No marks available")
else:
    print(f"Total: {total}")
    print(f"Average: {total / count}")

# Question-9
with open("source.txt", "r", encoding="utf-8") as file9_1:
    content = file9_1.read()

with open("destination.txt", "w", encoding="utf-8") as file9_2:
    file9_2.write(content)

# Question-10
# The question says the current directory is project/files.
# From there, ../data/marks.txt reaches project/data/marks.txt.
with open("Project/data/marks.txt", "r", encoding="utf-8") as file10:
    print(file10.read())

# Question-11
with open("numbers.txt", "r", encoding="utf-8") as file11:
    numbers = file11.readlines()

with open("even.txt", "w", encoding="utf-8") as even_file:
    with open("odd.txt", "w", encoding="utf-8") as odd_file:
        for line in numbers:
            if line.strip() != "":
                number = int(line)
                if number % 2 == 0:
                    even_file.write(str(number) + "\n")
                else:
                    odd_file.write(str(number) + "\n")

# Question-12
with open("raw.txt", "r", encoding="utf-8") as file12:
    lines = file12.readlines()

with open("clean.txt", "w", encoding="utf-8") as clean_file:
    for line in lines:
        if line.strip() != "":
            clean_file.write(line)

# Question-13
search_word = "python"
occurrences = 0

with open("message.txt", "r", encoding="utf-8") as file13:
    words = file13.read().split()
    for word in words:
        if word.lower() == search_word.lower():
            occurrences += 1

print(f"Occurrences: {occurrences}")

# Question-14

with open("student_marks.txt", "r", encoding="utf-8") as file14:
    with open("result.txt", "w", encoding="utf-8") as result_file:
        for line in file14:
            if line.strip() != "":
                name, mark = line.split()
                if int(mark) >= 40:
                    result_file.write(name + " Pass\n")
                else:
                    result_file.write(name + " Fail\n")

# Question-15
new_message = "Day 2: Learned file handling"

# with open("diary.txt", "a", encoding="utf-8"):
#     pass

with open("diary.txt", "r", encoding="utf-8") as diary_file:
    old_content = diary_file.read()

with open("diary.txt", "a", encoding="utf-8") as diary_file:
    if old_content != "" and not old_content.endswith("\n"):
        diary_file.write("\n")
    diary_file.write(new_message + "\n")
