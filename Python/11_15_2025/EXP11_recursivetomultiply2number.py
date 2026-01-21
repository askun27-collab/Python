def recursive_multiply(a,b):
   if(b == 0):
      print(a)
   else:
     recursive_multiply(a+a, b-1)

a = int(input('Enter a: '))
b = int(input('Enter b: '))
print(recursive_multiply(a, b))