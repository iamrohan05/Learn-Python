# Function with paramaterized parameter
def Average(a,b,c):
    A=(a+b+c)/3
    print(A)
    return A

Average(1,2,3)

# Function with default parameter
def Multiplication(i=1,j=3,k=9):
    M=i*j*k
    print(M)
    return M

Multiplication()

# Prcatice Question
def Length(List):
    A= print(len(List))
    return A
List=[23,452,13,44.3,2]
Length(List)
 

def PrintList(List):
    for ele in List:
        print(ele,end=" ")

   
PrintList(List)

# Practice Question 2
print("\n")
def Factorial(n):
    fac=1
    for ele in range(1,n+1):
        fac*=ele
        
    print(fac)
    return fac

Factorial(5)

#Practice Question 3
USD=100
def Convert(US):
    I=US*83
    print("Value of USD:",US,"to Inr:",I)
    return I

Convert(USD)

def Number(num):
    if(num%2==0):
        print("Even")
    else:
        print("Odd")
Number(12)
Number(5)

#Recursions
def show(n):
    if (n==5):
        return
    print(n)
    show(n+1)
show(1)

def factorial(n):
    if (n==0):
        return
    if(n==1):
        return 1
    else:
        return n*factorial(n-1)
print(factorial(5))

def Sum(n):
   if (n==6):
       return 0
   else:
       return n+Sum(n+1)
   
print(Sum(1))


List=[1,2,3,4,5,6]
def printtt(List,i=0):
    if (i==len(List)):
        return
    else:
        print(List[i])
        return  printtt(List,i+1)
    
printtt(List)










