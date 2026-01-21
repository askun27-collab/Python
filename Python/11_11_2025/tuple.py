#To create a tuple

my_tuple = (121, 43, 654, 'hello', 784.65, 'bye')

print(type(my_tuple))

tuple2 = (6)
print(type(tuple2))

tuple3 = (6,)
print(type(tuple3))

my_tuple1 = (121, 43, 654, 784.65)

print(len(my_tuple1), max(my_tuple1), min(my_tuple1), sum(my_tuple1))

#Unpacking a tuple
a, b, c, d = my_tuple1
print(a, b ,c, d)

t = (22, 11, 33, 44, 66, 22, 44)
