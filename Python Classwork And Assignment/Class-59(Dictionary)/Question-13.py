students = {'Asha': 101, 'Ravi': 102, 'Mina': 103}
s={}
for key,value in students.items():
    s.update({value:key})
print(s)
