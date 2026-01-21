
def recursive_add(a,b):
   if(b == 0):
      print(a)
   else:
     recursive_add(a+1, b-1)



a = int(input('Enter a: '))
b = int(input('Enter b: '))
recursive_add(a, b)