#Aggregate calculator

math = int(input("Enter marks of math: "))
bio = int(input("Enter marks of biology: "))
chem = int(input("Enter marks of chemistry: "))
phy = int(input("Enter marks of physics: "))
eng = int(input("Enter marks of english: "))
cs = int(input("Enter marks of computer science: "))

percentage = (math+chem+bio+phy+eng+cs)/6

print(f"Your aggregate is {percentage}%")