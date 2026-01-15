
#Accept a number and print all even number and odd number till that number

##For Even##

print("Enter A Number :")
iNo1 = int(input())

print("Even Number")
for I in range(2,iNo1+1,2):
   print(I)

print("Odd Number")
for I in range(1,iNo1,2):
   print(I)