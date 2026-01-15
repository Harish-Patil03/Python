
#Input :11
#
# odd number 1 , Square is 1
# even number 2 , Square is 4
# odd number 3 , Square is 9
# even number 4 , Square is 16

print("Enter A number")
x = int(input())

for i in range(1,x+1,1):
    if i % 2 ==0:
        print("Even Number",i,"Square Is",i*i)
        print(i)
    else:
        print("Odd Number",i,"Square is",i*i)
        print(i)
        