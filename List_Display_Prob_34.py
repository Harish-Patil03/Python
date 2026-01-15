
#QUESTION => # Ask th user to enter a few number
             # and store them in a list
             # Then go through the list
             # Print Only the even numbers.

lis = []

print("Enter A Number ")
x = int(input())

print("Enter Random Numbers to be added in list")
for i in range (0,x):
    y = int(input())
    lis.append(y)

print('Even List')
for j in lis:
    if (j % 2 ) ==0:
        print(j)
        
# lis = [11,2,3,4,5,10]
# print("Sum of Lis is :",sum(lis))



         
