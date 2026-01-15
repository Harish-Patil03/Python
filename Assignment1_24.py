##Q1. Write a program which contains one function named as Fun() . That function should display " Hello from Fun " on Console 

Fun = ("Hello From Fun")
print(Fun)

#2. Write a program which accept name from user and display length of its name 

user = "pratik"
for i in user :
    print(i)

cnt = 0
for i in user :
    cnt = cnt + 1
print("Length of word ",user , "is:",cnt)

##3. Write a program which contains one function named as ChkNum() 
#Which accept one parameter as number If number is even it should 
#display "Even Number " otherwise display "Odd Number " on Console 

print("Enter a number")
chkNum = int(input())

if ( (chkNum) % 2 ) == 0:
    print("Number is Even")
else :
    print("Number is Odd")

##4. Write a program which contains one function named as Add() which 
#accepts two numbers from user and return addition of that two 
#numbers 

Add1 = 21
Add2 = 33
print(Add1 + Add2)

##5. write a program which display 5 times “Your Name” on screen using 
#both For Loop and While Loop 

print("For loop")

for i in range(5) :
    print("Your Name")

print("While loop")

x = 0
while x < 5:
    print("Your Name")
    x += 1


##6. write a program which display 10 to 1 on screen using both “For 
#Loop” and “While Loop” 
print("For Loop")
for i in range (10,0,-1):
    print(i)

print("While Loop")
x = 10
while x >= 1 :
    print(x)
    x -= 1


##7. write a program which accept number from user and check 
#whether that number is positive or negative or zero 

x = 0
print("Given number is :",x)

if x > 0 :
    print("Number is Positive")
elif x < 0 :
    print("Number is Negative")
else :
    print("Number is zero")

##8. Write a program which contains one function that accept one 
#number from user and returns true if number is divisible by 5 
#otherwise false 

num = int(input())
if num / 5 :
    print("TRUE")
else :
    print("FALSE")


##Q9. Write a program which accept number from user and print that 
#many number of " * " on screen 

num = int(input("Enter a number: "))

for i in range(num):
    print("*", end=" ")

#10. Write a program which displays first 10 even numbers in screen 

print("First 10 Even Number")
