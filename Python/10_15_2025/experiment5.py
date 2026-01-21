#Greatest number from 3 values read
n1 = float(input("Enter number 1: "))
n2 = float(input("Enter number 2: "))
n3 = float(input("Enter number 3: "))

if(n1>n2 and n1>n3):
    print(f"{n1} is greatest")
elif(n2>n1 and n2>n3):
    print(f"{n2} is greatest")
elif(n3>n1 and n3>n2):
    print(f"{n3} is greatest")
else:
    print("Some values are same")