user_input = input("Enter Any Sentence : ")
count = 0
for i in user_input:
    if i.isalpha():
        if i not in "aeiouAEIOU":
            count += 1
print(f"Consonants = {count}")