student = {'name':'Sam', 'age':20, 'd_o_b': (12,3,2005), 'native':'Indian'}

print(student.keys(), student.values())                       #To show the keys or values
print(list(student.keys()))
print(student.items())                                        #To show both key-value in a tuple

details = {'degree':'Post-graduation', 'Branch': 'CSE'}

student.update(details)                                       #Adds elements of details to student
print(student)

student.pop('native')
print(student)

student.popitem()                                             #Deletes last item
print(student)

student_copy = student.copy()                                 #Shallow Copyistudenng
student['age']=25

print(student_copy, student)


keys = ['coursecode', 'coursename']                           #To create a new dictionary with keys only given, values will be
new_dict = dict.fromkeys(keys)
print(new_dict)
