def fib(n):
    for i in range (n-1):
        if n < 2:
            return n
        a, b = 0, 1
        for _ in range(2, n+1):
            a, b = b, a + b
        return b
    print (b, end= ' ')


n = int(input('Enter a number: '))
fib(n)

