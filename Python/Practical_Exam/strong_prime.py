def create_list(n,m):
    l1 = []
    for i in range (n,m+1):
        val = int(input(f'Enter value {i}: '))
        l1.append(val)
    return l1

def fact(n):
    f = 1
    for i in range(1,n+1):
        f = f*i
    return f

def prime_in_range(n, m):
    for i in range(n,m+1):
        for j in range(2,i):
            if(i%j==0):
                break
        else:
            print(i, end=' ')

def strong(n, m):
    l = []
    for i in range(n,m+1):
        l.append(i)
    l1 = []
    for j in l:
        idk = 0
        while j > 0:
            digit = j%10
            j = j//10
            idk = idk+fact(digit)
            if idk == j:
                print(f'{j} is strong')
        
