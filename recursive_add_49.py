
#Write a program to add all numbers upto the given number

def Add(No):
    print("No ",No)
    if No <= 0 :
        return 0
    else:
        return (No + Add(No - 1))
    
Ans = Add(4)

print("Ans of Summstion :",Ans)