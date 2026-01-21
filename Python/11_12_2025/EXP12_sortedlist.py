n1 = int(input('Number of elements in list 1: '))
l1 =[]
for i in range(1,n1+1):
    value1 = int(input("Enter number: "))
    l1.append(value1)
l2 = []
n2 = int(input('Number of elements in list 2: '))
for i in range(1,n2+1):
    value2 = int(input("Enter number: "))
    l2.append(value2)
l3 = l1+l2

l4 =[]
l5 =[]
for i in l3:
    if (i%2 == 0):
        l4.append(i)
        l4.sort()
    else:
        l5.append(i)
        l5.sort()

print(f'The list in which even no.s come before odd no.s and are sorted is: {l4+l5}')