num1 = float(input("Enter number 1: "))
num2 = float(input("Enter number 2: "))

if(num1%num2 == 0):
    print(f"{num1} is a factor of {num2}")
else:
    print(f"{num1} is NOT a factor of {num2}")