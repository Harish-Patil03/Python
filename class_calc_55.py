
class calculator:
    def __init__(self,No1,No2):
        self.No1 = No1
        self.No2 = No2


    def addition(self):
        print()
        print("------Addition----")
        print("First Number is :",self.No1)
        print("second Number is :",self.No2)
        print("Addition of two number is :",self.No1 + self.No2)


    def substraction(self):
        print()
        print("------substraction----")
        print("First Number is :",self.No1)
        print("second Number is :",self.No2)
        print("Substraction of First Number minus Second Number is : ",self.No1-self.No2)
        print("Substraction of Second Number minus First Number is : ",self.No2-self.No1)

    def multiplication(self):
        print()
        print("------multiplication----")
        print("First Number is :",self.No1)
        print("second Number is :",self.No2)

    def division(self):
        print()
        print("------Division----")
        print("First Number is :",self.No1)
        print("second Number is :",self.No2)

    def power(self):
        print()
        print("------power----")
        print("First Number is :",self.No1)
        print("second Number is :",self.No2)

    def square(self):
        print()
        print("------square----")
        print("First Number is :",self.No1)
        print("second Number is :",self.No2)

No1 = int(input("Enter a Number : "))
No2 = int(input("Enter a Number : "))

obj = calculator(No1 , No2)
obj.addition()
obj.substraction()
obj.multiplication()
obj.division()
obj.power()
obj.square()
