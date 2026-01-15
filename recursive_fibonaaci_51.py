
# 0 + 1 + 1 + 2 + 3 + 5 + 8 + 13 + 21 + 34

def fibo_recursion(n):
    if n <= 1:
        return n
    else:
        print("N :",n,"|N -1 :",n-1,"|N - 2 :",n-2)
        return(fibo_recursion(n-1) + fibo_recursion(n-2))
    
nterm = 6

if nterm <= 0:
    print("Please Enter a positive interger....")
else:
    for i in range(0,nterm,1):
        print(fibo_recursion(i))

