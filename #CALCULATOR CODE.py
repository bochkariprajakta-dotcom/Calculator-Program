#CALCULATOR CODE

num1=float(input("Enter 1st number:"))
num2=float(input("Enter 2st number:"))

print("Choose Operation:")
print("1.Adittion")
print("2.Subtraction")
print("3.Multiplication")
print("4.Division")

choice=int(input("Enter your choice(1/2/3/4):"))

if choice==1:
    print("Result:",num1+num2)
elif choice==2:
    print("Result:",num1-num2)
elif choice==3:
    print("Result:",num1*num2)
elif choice==4:
    if num2!=0:
     print("Result:",num1/num2)
    else:
       print("Cannot divide by zero")
else:
   print("Invalid Input")
