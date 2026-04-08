
print("OBSERVE CASE DISCIPLINE")
operation=input("What numerical operation would you want to perform(+,*,/,-)")


if operation == '+':
   a=input("Enter a:")
   b=input("Enter b:")

   sum=int(a)+int(b)
   print("The sum is=",sum)

elif operation == '*':
  a=input("Enter a:")
  b=input("Enter b:")

  Multiplication=int(a) * int(b)

  print("the product is=",Multiplication)
  
elif operation == '/':
   a=input("Enter a:")
   b=input("Enter b:")

   Div=int(a) * int(b)
   Remainder=int(a) % int(b)
   
   print("the solution is=",Div,"with a remainder of",Remainder,)


elif operation == '-':
   a=input("Enter a:")
   b=input("Enter b:")

   Sub=int(a) - int(b)

   print("the solution is", Sub)


else:
   print("YOU'VE ENTERED THE WRONG INPUT")
