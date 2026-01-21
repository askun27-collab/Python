d2 = {'name' : 'Abhijit', 'age' : 18, 'College' : 'SJCET'}
print(d2.get('name'))
print(d2.get('gender'))
print(*d2.get('gender', 'Not Found'))

d2['gender'] = 'male'
print(d2)

del d2['College']
print(d2)
