from sys import *

print("----Demostration of Accepting user input with command line Arugument----") 
print()

print("total number of argument :",len(argv))
print("name of the application :",argv[0])
print("first argument :",argv[1])

# print("second argument :",argv[2])

print("second argument :",argv[2])

iNo1 = int(argv[1])

iNo2 = int(argv[2])

Ans = iNo1 + iNo2

print("Addition of two number is :",Ans)