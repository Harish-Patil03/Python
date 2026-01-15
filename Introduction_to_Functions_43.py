
def Addition():
    print('Inside Function')
    No1 = 101
    No2 = 102
    Ans = No1 + No2
    return Ans

print("Before Function Call")
summation = Addition()
print("After Function Call")

print(summation)

#Default Arguments
#Default Arguments are given no parameter are received then the
#values in function declaration will be used

def my_func(a=1, b=3):
    print(a, b)

my_func()


# Positional Arguments
# Acceptance of values Depends on Position of Arguments and accepts in given Sequence
def my_func(a=1, b=3):
    print(a, b)

my_func()


# Keyword Arguments
# Based on Keywords used in function Call and Function Declaration
# If Arguments in Function declaration are used in function calls then those
# values will be used as per the Keyword irrespective of the position
def my_func(a=1, b=3):
    print(a, b)

my_func(b = 20, a = 10)
my_func()


#TYPES OF VARIABLES 

#GLOBAL - Variables that can be uesd throught code and can not be repeated
#            is called as a gobal variables
#LOCAL - Variable that can be used in a perticular block of code and can be 
#           repeated again is call as a local variables


