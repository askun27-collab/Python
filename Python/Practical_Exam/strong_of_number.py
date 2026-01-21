def fact(n):
    f = 1
    for i in range(1,n+1):
        f = f*i
    return f

def strong(n):
    l = []
    while n>0:
        digit = n%10
        l.append(digit)
        n = n//10
    print(l)
    x = 0
    for i in l:
        x += fact(i)
        if x == n:
            print(f'{n} is a strong number')

strong(145)