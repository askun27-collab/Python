#set methods
a = {1,2,3}
a.add(4)
print(a)
a.update([3,4,5,6])
print(a)
a.remove(4)
print(a)
a.discard(5)
print(a)
a.pop()
print(a)
a.clear()
print(a)

a = {3,4,5,6}
b = {1,2,3}

print(a.union(b))
print(a.intersection(b))
print(a.difference(b))
print(a.symmetric_difference(b))

x = {'a','b','c',}
y = {'c', 'd', 'e', 'f'}
print(x.union(y))
print(x.intersection(y))
print(x.difference(y))
print(x.symmetric_difference(y))