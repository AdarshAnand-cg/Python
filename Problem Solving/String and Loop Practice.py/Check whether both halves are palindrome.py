str=input("Enter The String:-")
print("Yes" if str[0:len(str)//2] == str[(len(str)//2)-1::-1] and str[(len(str)//2):]== str[(len(str)-1):(len(str)//2)-1:-1] else "No")

