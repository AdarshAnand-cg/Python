user_input = input("Enter Any Sentence : ").split()
char = int(input("Enter The Target Integer whose count you want to see : "))
count_char = 0
for i in user_input:
    if int(i) == char:
        count_char += 1
print(f"Count = {count_char}")
