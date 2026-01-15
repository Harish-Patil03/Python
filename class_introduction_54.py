
#Defination:-
#              Class is a blueprint of the program which we used to creating objects
#              Class contain various funcctions which can be accessed esing such objects
#              Important concepts for object oriented programming
#              class
#       Objects
#       Functions
#       Construtor
#       Destructor
#Object Oriented Properties :
#               Data Abstraction
#               Polymorphism
#               Encapsulation
#               Inheritance

class student :
    def __init__(self,name ,age, gender ,std):
        self.name = name
        self.age = age
        self.gender = gender
        self.std = std

    def displayinfo(self):
        print("-----Student Details-----")
        print("Name     :",self.name)
        print("Age      :",self.age)
        print("Gender   :",self.gender)
        print("Std      :",self.std)

obj = student("Tejas",23,"M","Post Graduate")
obj1 = student("Pratik",23,"M","Graduate")

obj.displayinfo()
obj1.displayinfo()




