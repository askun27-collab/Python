#To find sum of n natural numbers

n = int(input("Enter a number: "))
if(n < 1):
    print("Invalid Input")

sum = 0

for i in range(1,n+1):
    sum += i

print(sum)

