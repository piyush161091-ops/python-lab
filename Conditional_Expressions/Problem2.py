m1 = int(input("Enter marks of 1st subject: "))
m2 = int(input("Enter marks of 2nd subject: "))
m3 = int(input("Enter marks of 3rd subject: "))

total = m1 + m2 + m3
percentage = (total / 300) * 100
print("Your percentage is:", percentage)

if ((m1 > 33) and (m2 > 33) and (m3 > 33) and percentage > 40):
    print("You have passed the exam.")
else:
    print("You have failed due to insufficient marks in one or more subjects.")