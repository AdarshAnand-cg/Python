user_input = input("Enter Any Sentence : ")
count_vowel = count_consonant = 0
for i in user_input:
    if i.isalpha():
        if i in "aeiouAEIOU":
            count_vowel += 1
        else:
            count_consonant += 1
print(f"Vowels = {count_vowel}\nConsonants = {count_consonant}")