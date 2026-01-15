
Mainlis = []
InnerList1 = []
InnerList2 = []
InnerList3 = []

for i in range(0,9):
    if i < 3:
        x = int(input("Enter A number to append in a list :"))
        InnerList1.append(x)
    if i >= 3 and i < 6:
        x = int(input("Enter A number to append in a list :"))
        InnerList2.append(x)
    if i >= 6:
        x = int(input("Enter A number to append in a list :"))
        InnerList3.append(x)

Mainlis.append(InnerList1)
Mainlis.append(InnerList2)
Mainlis.append(InnerList3)

print("Original list",Mainlis)
for i in Mainlis:
    for j in range(0,len(i)):
        print("Current value :",i[j])
        print("Updated value :",i[j]*2)
        print("-----------------------")
        print()
        i[j] = i[j]*2

print("Updated list",Mainlis)
