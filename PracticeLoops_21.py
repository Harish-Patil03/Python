
#Input :11
#
# print("odd number :1")
# print("even number :2")
# print("odd number :3")
# print("even number :4")

print("Enter a number :")
x = int(input()) 

for i in range(1,x+1,1):
   if i % 2 ==0:
      print("Even Number")
      print(i)
   else:
      print("Odd Number")
      print(i)

   
   