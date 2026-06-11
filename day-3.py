#age = int(input("Enter your age:"))
#if age > 18:
#  print("Adult")
#else:
 #print("Minor")
#marks = int(input("Enter your marks:"))
##if marks > 40:
#    print("Pass")
#else:
 #   print("Fail")
num1 = float(input("Enter first number:"))
num2 = float(input("Enter second number:"))
choice = input("Enter operation(+,-,/,*):")
if choice =="+":
    print("Result=",num1 + num2)
elif choice =="-":
   print("Result=",num1 - num2)
elif choice =="/":
    print("Result=",num1 / num2)
elif choice =="*":
    print("Result=",num1 * num2)
else:
    print("Invalid operations")
