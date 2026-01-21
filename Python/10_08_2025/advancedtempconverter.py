#To Convert Celius to Farenheit and vice versa

unit = int(input("To convert Celcius to Farenheit enter 1: \nTo convert Farenheit to Celcius enter 2: \n"))
if unit==1:
    C = int(input("Enter temperature in C: "))
    print(f"{9*(C/5)+32}F")

if unit==2:
    F = int(input("Enter temperature in F: "))
    print(f"{5*(F-32)/9}C")

