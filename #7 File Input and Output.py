''' Characters and its meaning
"r"=read
"w"=write and deletes the data from the File
"a"=append data at the end of an existing File
"x"=creates a new file and open it for writing
"b"=binary Mode
"t"=text mode(default)
r+=read and overwrite
a+=reads and append
w+=delete all data and write
'''

# Syntax to read data from a file
File=open("hello.txt","r")
Data=File.read()
Data1=File.readline()#Reads a whole line)
print(Data)
print(Data1)
File.close()
# Syntax to write data in a file
File=open("byebye.txt","w")
File.write("BYE BYE NEPAL")
File=open("byebye.txt","a")
File.write("\n""BYE BYE Indian mfs")

# with Syntax
with open("hello.txt","w+") as f:
    f.write("My name is Rohan Bhandari")
    f.seek(0)
    data=f.read()
    print(data)

#Deleting the file
import os #os is a builtin python module
os.remove("rohann.txt")
os.remove("hello.txt")

#Practice Questions
with open("practice.txt","w") as file:
    file.write("Hi everyone""\n""we are learning File I/O""\n""using Java""\n""I like programming in Java")

with open("practice.txt","r") as file:
   data=file.read()
   newdata=data.replace("Java",'Python')
   print(newdata)
   if(data.find("learning")):
       print("Found")
   else:
       print("Not found")



with open("practice.txt","r") as f:
   data= f.readline()
   
def get_line():
    word="learning"
    line=1
    data=True
    with open("practice.txt","r") as f:
        while data :
            data=f.readline()
            if(word in data):
                print(line)
                return
            line+=1
        
    return -1
get_line()

i=0            
count=0
data=True
with open("practice.txt","r") as f:
    data=f.read()
    nums=data.split(",") #Breaks that string into a list
    while i<len(nums):
      if (int(nums[i])%2==0):
         count+=1
      i+=1

print("Number of even numbers:", count)
    
            