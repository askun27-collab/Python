#Dictionary
d1 = {'name' : "Abhijit", 'age' : 18}
print(type(d1))

#Access Elements
print(d1['name'])
print(d1['age'])
print(d1.get('name'))
print(d1.get('gender'))
print(d1.get('gender','Not found'))

#Add new elements or 
d1["gender"]="male" #Can and a new key and value or update an existing value
print(d1)

#Remove elements
del d1['gender']
print(d1)
d1.pop('age')
print(d1)

