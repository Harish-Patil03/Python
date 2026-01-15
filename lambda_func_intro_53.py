
# def checkeven(n):
#     return n % 2 == 0

n = [4,7,9,6]

# if checkeven(n) == True:
#     print("Even Number")
# else:
#     print("Odd Number")


ans = lambda n : n % 2 == 0

answer = filter(ans,n)
print(list(answer))


