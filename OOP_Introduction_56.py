
# Class is a collection of Objects. Classes are blueprints for creating objects,
# Object is an instance of class.
# Object represents a specific implementation of the class and holds its own data.

#Inheritance - Properties of parent class can be inherited by chlid class 
# Types of Inheritance :
#           Single level Inheritance


class Dog :
    species = "canine"

    def __init__(self,name,age):
        self.name = name
        self.age = age
    
    def display_info(self):
        print(f"Dog`s Name : {self.name}")
        print(f"Dog`s age : {self.age}")

class Labrador(Dog):
    def sound(self):
        print("Labrador woofs !!!!")

class GuideDog(Labrador):
    def Guide(self):
        print(f"{self.name} is a Guideing of {self.species} unit")

#Multiple Inheritance

class Friendly :
    def great(self):
        print("Friendly !!!")

class GoldenRetriver(Dog , Friendly):
    def sound(self):
        print("Golden Retriever Barks !!!")

def main():
    print("-------Starter point-------")

    print("------Single Level Inheritance-------")
    lab = Labrador("tiger",1)
    lab.display_info()
    lab.sound()

    print()

    print("------Multi level Inheritance-------")
    gd = GuideDog("Harry",1)
    gd.display_info()
    gd.Guide()
    gd.sound()

    print()

    print("------Multiple Inheritance-------")
    retriver = GoldenRetriver("charlie",3)
    retriver.display_info() 
    retriver.sound()

if __name__ == "__main__":
    main()

