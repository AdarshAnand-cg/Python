user_input = input("Enter Any Word/Sentence : ")
count = 0
for i in user_input:
    if i in "aeiouAEIOU":
        count += 1
print(f"Vowels = {count}")