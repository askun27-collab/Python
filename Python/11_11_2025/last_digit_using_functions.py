#To find last digit of a given number
def last_digit(n):
    last_number = n[-1]
    print(f"Last digit of {n} is {last_number}")

num = input("Enter a number: ")
last_digit(num)