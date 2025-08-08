print("Rohan is a king guys")
a="10.55"
a=float(a)
b=10
c="Nepal"
e='5'
sum=a+b
print(a,b,c,e)
print((a==b))
print((a!=b))
# Logical Operators
Val1=True
Val2=True
print("And operator:", Val1 == Val2 and Val2 != Val1)
print("Or operator:", Val1 !=Val2 or Val2 == Val1)
print("Not operator:", not (a==b))
print("Not operator:",not (a!=b))
print(sum)
print(type(a))
# Taking input
# Taking input converts any data type into a string
name=input("Enter your name: ")
print("Welcome to the harsh and difficult world of coding Mr",name)
# Taking input as a number
name=int(input("Enter a number: "))
print(name,"is my luckiest number")
print(type(name))
# Input and print the sum of two numbers
string1="Hello "
string2="World"
print(string1+string2)
Number1=int(input("Enter your first number: "))
Number2=int(input("Enter your second number:"))
Sum=Number1+Number2
print("The sum of two number is:",Sum)
# Input side of the square then the area
l=int(input("Enter the length of the square:"))
Area=l*l
print("The area of square is:",Area)
a=float(input("Enter floating number one: "))
b=float(input("Enter floating number two: "))
c=float(input("Enter floating number three: "))
print("Average:",(a+b+c)/3)
print(a>550)
# Calculating length and combining strings
string1="Rohan"
string2="Bhandari"
string3="Nepal"
FinalString= string1+" "+ string2
length=len(string3)
print(length)
print(len(string1))
print(len(string2))
print(FinalString)
print(len(FinalString))
print(FinalString[6:15])
print(FinalString[-8:len(FinalString)])
print(len(FinalString[6:15]))
# String short cut keys
String="rohini"
print(String.endswith("n"))
print(String.capitalize())
print(String.replace("i","a"))
print(String.find("r"))
print(String.count("i"))
print(String[1:3])
print(String[-5:-3])


