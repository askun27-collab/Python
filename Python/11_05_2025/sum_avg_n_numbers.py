n = int(input("Enter a number: "))

sum = 0

for i in range(1,n+1):
    sum += i
    
avg = sum/n

print(f"The sum is {sum} and average is {avg}")