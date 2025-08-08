#Single Inheritance && Multi-level heritance
class Car:
     @staticmethod
     def start():
          print("Started")

     @staticmethod
     def off():
          print("Car is off")

class Toyota(Car):
     def __init__(self,name):
          self.name=name

s=Toyota("King")
print(s.name)
s.start()
s.off()

class King:
     def __init__(self,type):
          self.type=type

s=King("Electric")
print(s.type)
   


class Car:
     def __init__(self,type):
          self.type=type

     @staticmethod
     def start():
          print("Started")

     @staticmethod
     def off():
          print("Car is off")

class Toyota(Car):
     def __init__(self,name,type):
          self.name=name
          super().__init__(type) #super() helps us to call parent method of a class

s=Toyota("Fornuner","electric")
print(s.name)
print(s.type)
s.start()


class Person:
    name="Rohan"

    @classmethod # Helps us top make change in the attributes of class itself
    def changeName(cls,name):
         cls.name=name

   
    def __init__(self,maths,sceince):
        self.maths=maths
        self.sceince=sceince
    @property #It acts like a value or attribute not like an action
    def percentage(self):
        return str((self.maths+self.sceince)/2)

p1=Person(50,100)
print(p1.percentage)
p1.maths=75
print(p1.percentage)
p1.changeName("King")
print(p1.name)
print(Person.name)