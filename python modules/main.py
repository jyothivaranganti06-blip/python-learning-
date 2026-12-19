#importing the module :there 4 methods ti import a module
#method 1 : import the complete module
# import basic_calculator
# r1=basic_calculator.add(3,8)
# print(r1)

#method 2: import specific function
# from basic_calculator import subtract
# print(subtract(9,4))

#method 3: import with alias
# import basic_calculator as bcal
# print(bcal.multiply(3,5))

#method 4: import everything
# from basic_calculator import *
# print(add(4,5)) 

# taking input from user
import basic_calculator
a=float(input("enter the first number: "))
b=float(input("enter the second number: "))
print(basic_calculator.add(a,b))
print(basic_calculator.subtract(a,b))
print(basic_calculator.multiply(a,b))
if b==0:
    print("can't divide by zero")
else:
    print(basic_calculator.divide(a,b))
