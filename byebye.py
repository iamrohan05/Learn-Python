List=[1,3,3,4,5,6,6,8,8]
def EvenOdd(List):
    Ecount=0
    Ocount=0
    for ele in List:
        if ele%2==0:
            Ecount+=1
            
        else:
            Ocount+=1
    return Ocount, Ecount
        
print(EvenOdd(List))

def Sum(List):
    sum1=0
    sum2=0
    for ele in List:
        if ele%2==0:
            sum1+=ele
        else:
            sum2+=ele
    return sum1 ,sum2
evensum,oddsum=(Sum(List))
print("Sum of even numbers:", evensum)
print("Sum of odd numbers:", oddsum)

def remove(List):
    list
    for ele in List:
        if (ele==(ele+1)):




