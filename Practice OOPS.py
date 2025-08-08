class Circle:
    def __init__(self,r):
        self.r=r
    def Area(self):
        a=self.r*self.r
        return a
    def Perimeter(self):
        p=(44/7)*self.r
        return p

c=Circle(7)
print(c.Area())
print(c.Perimeter())

class Employee:

    def __init__(self,role,dept,salary):
        self.role=role
        self.dept=dept
        self.salary=salary

    
    def showdetails(self):
        print("Role:",self.role)
        print("Department:",self.dept)
        print("Salary:",self.salary)

class Engineer(Employee):
    def __init__(self,name,age):
        self.name=name
        self.age=age
        super().__init__("Chor","Khate",1)

e=Engineer("Ashish",22)
e.showdetails()
print(e.name)


class Order:
    def __init__(self,item,price):
        self.item=item
        self.price=price

    def __gt__(self,Order2):
        return self.price>Order2.price
       

Order1=Order("Eggs",90)
Order2=Order("Milk",122)
print(Order1>Order2)
if(Order1>Order2):
            print("Price of Order1 is greater than price of Order2")
else:
            print("Price of Order2 is greater than price of Order1")    