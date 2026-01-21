def fib(n):
    x = 0
    y = 1
    l = [0,1]
    for i in range(n-1):
        z = x+y
        l.append(z)
        x=y
        y=z
    return l
