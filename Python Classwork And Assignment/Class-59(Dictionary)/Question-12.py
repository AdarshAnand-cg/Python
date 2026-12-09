names = {'Asha': {'Math': 90, 'Science': 85}, 'Ravi': {'Math': 78, 'Science': 92}}
print(names.keys())
student = input("Enter The Student Name From Above : ")
subject = input("Enter The Subject Name (Math or Science) : ")
print(names[student][subject])