


def Facts(No):
    print("No",No)
    if No <= 0 :
        return 1
    else:
        return (No * Facts(No-1))
    
Ans = Facts(5)

print("Ans of Factorial :",Ans)