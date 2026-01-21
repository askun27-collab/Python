def create_list(n):
    l1 = []
    for i in range (1,n+1):
        val = int(input(f'Enter value {i}: '))
        l1.append(val)
    return l1

def even_list(l):
    l2 = []
    for i in l:
        if i%2 == 0:
            l2.append(i)
    print(f'List with even numbers is: {l2}')

n = int(input('Enter number of elements in list: '))
list1 = create_list(n)
even_list(list1)