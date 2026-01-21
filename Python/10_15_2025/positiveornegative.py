num1 = float(input("Enter a number: "))

if(num1 < 0):
    print(f"{num1} is negative")
elif(num1 > 0):
    print(f"{num1} is positive")
else:
    print("Input is 0")