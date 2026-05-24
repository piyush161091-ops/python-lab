import os
directory = "D:/Python/Chapter 1 - PS"
# for filename in os.listdir(directory):
contents = os.listdir(directory)
print(contents)

#Comparison Operator
d = 5==5
print(d) #returns true

#Logical operators
e = True and False
print(e) #returns false

e = True or False
print(e) #returns True

e = not True
print(e) #returns False

a = "31.2"
b = float(a)
print(b) #returns 31.2
print(type(b)) # returns <class 'float'>

a = input("Enter a number: ")
b = input("Enter another number: ")
sum1 = a + b
sum = int(a) + int(b)
print("The sum of these two numbers is ", sum) #sum of integers
print("The sum of these two numbers is ", sum1) #concatenation of strings
print("The sum of these two numbers is ", a>b) #comparison of strings returns true/false - The sum of these two numbers is  True

a=2
print("Square of a number is : ", a^2) #invalid operator for square
print("Square of a number is : ", a**2) #correct operator for square   #returns 4
print("Square of a number is : ", a*a) #correct operator for square   #returns 4