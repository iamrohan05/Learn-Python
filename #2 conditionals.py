# Conditionals Question No 1
marks=80
if(marks>=90):
    Grade="A"
elif(marks<90 and marks>=80):
    Grade="B"
elif(marks<80 and marks>=70):
    Grade="C"
elif(marks<70):
    Grade="D"
else:
    print("Invalid Grade")
    
print("The grade is:",Grade)

#Conditionals Question No 2
Number=int(input("Please enter a number:"))
if(Number%2==0):
    print("It is even")
else:
    print("It is not even")
#Conditionals Question No 3
First=int(input("Enter your first number:"))
Second=int(input("Enter your second number:"))
Third=int(input("Enter your third number:"))
if(First>=Second and First>=Third):
    print("The greatest is:",First)
elif(Second>=First and Second>=Third):
    print("The greatest is:",Second)
else:
    print("The greatest is:",Third)
Number=int(input("Enter a number:"))
if(Number%7==0):
    print("It is a multiple of 7")
else:
    print("It is not a multiple of 7")