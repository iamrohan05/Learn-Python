# Creating a class named Anime
# A class can only have one constructor
class Anime:
    Favorite="Luffy" #Class attribute common for all objects

    # Default Constructor: This method runs automatically when an object is created
    def __init__(self): 
        print("Details of Anime")

    #Paramaterized constructor
    def __init__(self,Name,Rating,Episodes):
        print("Details of Anime:")
        self.Name=Name
        self.Rating=Rating
        self.Episodes=Episodes

# Creating an object of the Anime class (this also triggers the constructor)
s1 = Anime("Naruto",10.5,570)
print(s1.Name,s1.Rating,s1.Episodes)
s2=Anime("One Piece",10.10,1130)
print(s2.Name,s2.Rating,s2.Episodes)
print(s1.Favorite,s2.Favorite)

class Student:
   
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    @staticmethod #We use this decorator when we dont need self as a paramater in our function
    def printt():
        print("Hello Sir")

    def Average(self):
        total=0
        count=0
        while count<len(self.marks):
            total+=self.marks[count]
            count+=1
        return total/3
s1=Student("Rohan",[98,97,88])
s2=Student("Ram",[1,2,3])
print(s1.Average())
s1.printt()
print(s2.Average())

class Account:
    def __init__(self,acc,balance):
        self.account=acc
        self.balance=balance

    def debit(self,amount):
        self.balance-=amount
        return amount
       
    def credit(self,amount):
        self.balance+=amount
        return amount
    
    def balancee(self):
        return self.balance

s1=Account(1234,1200)
print(s1.credit(10000))
print(s1.debit(5000))
print(s1.balance)