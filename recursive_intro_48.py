
def display(No):
    cnt = 0
    while (cnt < No):
        print("Hello : ",cnt)
        cnt = cnt +1

display(4)

#Introduction to recursion 

import sys
print(sys.getrecursionlimit())

# def display1(No):
#     cnt = 0
#     while (cnt < No):
#         print("Hello : ",cnt)
#         cnt += 1
#         display(No)

# display(4)

#Actual Recursion

def display2(No):
    if No > 0:
        print("Hello : ", No)
        No = No - 1
        display2(No)

display2(5)
