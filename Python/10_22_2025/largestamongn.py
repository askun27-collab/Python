#To find the largest number entered from n numbers entered
n = int(input("How many numbers would you like to enter?: "))
large = 0
for i in range(1, n+1):
    num = int(input(f"Enter number {i}: "))
    if(num>large):
        large = num

print(f"The largest number is {large}")