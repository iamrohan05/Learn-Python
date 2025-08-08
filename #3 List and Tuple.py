# List and tuples
marks=[33,67,12,55,89,93]
print(tuple(marks))
print(marks[0])
print(type(marks))
Information=["Rohan",55,'R',5.55] # Not allowed like this in C++
print(Information) # You CAN LIST THE WHOLE LIST BUT THIS COMMAND IS INVALID IN C++
print(Information[3])
print(len(Information))
marks[1]=5555
print(marks[1])
# WE can slice the lists
print(marks[0:2])
print(Information[0:2])
# Short cut keys
marks.append(55555)
print(marks)
marks.sort()
print(marks)
marks.sort(reverse=True)
print(marks)
marks.reverse()
print(marks)
marks.insert(2,0.5)#We need index
print(marks)
marks.pop(0)
marks.remove(33) #WE NEED INDEX TO POP AND THE ELEMENT ITSELF TO REMOVE
print(marks)

#Start of tuple
# Tuple is immutable which means we cannot change its value
tuple=(12,33,44,55,11)
print(list(tuple))
print(tuple[2])
print(tuple[-3:-1])
print(tuple.index(33))
print(tuple.count(33)) #Returns the index of the elment whereas count counts the total occurence of the element


#Questions
First=input("Enter the name of the first movie:")
Second=input("Enter the name of the first movie:")
Third=input("Enter the name of the first movie:")
Movie=[First,Second,Third]
print(Movie)

#Question No 2 (Copy() helps us to make a shallow copy)
List1=[55,"Rohan","Rohan",55]
List2=[1,2,3,5]
copy1=List1.copy()
copy1.reverse()
if(List1==copy1):
   print("Both are the same")
else:
   print("Diffrent")
copy2=List2[:] # Copying by slicing
copy2.reverse()
if(List2==copy2):
   print("Both are the same")
else:
   print("Diffrent")

