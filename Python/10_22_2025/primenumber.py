n = int(input("Enter a number: "))
x = 0
for i in range(2,(n//2)+1):
 
    if(n%i == 0):
        print('Not Prime number')
        break
else:
    print('Prime number')