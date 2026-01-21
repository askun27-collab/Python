def fact(n):
    f = 1
    for i in range(1,n+1):
        f = f*i
    return f

print(fact(1)+fact(4)+fact(5))

print(fact(4))

def prime_in_range(n, m):
    for i in range(n,m+1):
        for j in range(2,i):
            if(i%j==0):
                break
        else:
            print(i, end=' ')
 
prime_in_range(2,10)

def strong(n, m):
    l = []
    for i in range(n,m+1):
        l.append(i)

    for j in l:
        idk = 0
        while j > 0:
            digit = j%10
            j = j//10
            idk = idk+fact(digit)
        print(idk)

strong(140, 150)