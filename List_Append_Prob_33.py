

even_lis = []

print("Enter A Number As Size Of List")

alis = int(input())


while alis > 0:
    print("Remaining number of size ",alis)
    print("Enter a Number To Add in list")
    x = int(input())
    if x % 2 == 0:
        even_lis.append(x)
        alis = alis - 1
        print("Number is even ")
    else:
        print("Number Is Odd Can Not Be Added Into List")

print(even_lis)
