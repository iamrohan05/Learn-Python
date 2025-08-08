#Start of Loops

count=1
while count<6 :
    print(count)
    count+=1

# Backward loop
count=5
while count>0 :
    print(count)
    count-=1

print("Loop ended") 


tuple=(1,4,9,16,25,36)
i=0
while i<len(tuple) :
    if(tuple[i]==9) :
        print("Number found")
    else:
        print("Not found")
    i+=1

    # Break and continue
i=0
while i<5 :
    if i==2:
        i+=1
        continue
    elif i==4 :
        break
    print(i)
    i+=1

#For loops
List=[1,2,3,4,5]
for val in List:
    print(val )
string="Rohan"
for letters in string:
    if (letters=='a'):
        print("STOP.")
        break
    print(letters)

List=(1,2,3,4,5,6)
index=0
for numbers in List:
    if(numbers==5):
        print("STOP.Found at index",index)
        break
    print(numbers,end=" ")
   

#Range Functions 
for num in range(5):
    print(num)

for i in range(1,3):
    print(i)

for j in range(50,101,2): #(Start,End,Gap)
    print(j)

# Using For loop
List1=[22,33,11,44,55,666,77]
for numbers in List1:
    print(numbers)

List=(22,33,11,44,55,666,77)
for numbers in List:
    if(numbers==55):
        print("Number Found")
        break
#   Practice problems
index=0
Sum=1
Number=5
while index<Number:
    Sum+=index 
    index+=1
print(Sum)
n=4
Factorial=1
for num in range(1,n+1):
    Factorial*=num
    print(Factorial)