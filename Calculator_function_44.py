
#Write a program to accept 2 numbers from user and perform
#Addition
#Substraction
#Multiplication
#Division

#Addition

No1 = int(input("Enter Number 1 :"))
No2 = int(input("Enter Number 2 :"))

print("---------Addition-----------")
def Addition(No1,No2):
    Ans = No1 + No2
    return Ans

Sum = Addition(No1,No2)
print(Sum)
print()

#Substraction
print("---------Substraction-----------")

def subtraction(No1,No2):
    Ans = No1 - No2
    return Ans

sub = subtraction(No1,No2)
print(sub)
print()

#Multiplication
print("---------Multiplication-----------")

def multiplication(No1,No2):
    Ans = No1 * No2
    return Ans

multi = multiplication(No1,No2)
print(multi)
print()

##Division
print("---------Division-----------")

def Division(No1,No2):
    Ans = No1 / No2
    return Ans

Div = Division(No1,No2)
print(Div)
print()

