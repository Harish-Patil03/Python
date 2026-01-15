
# Normal list = [1 to 100]

NormalList = []
for i in range(1,101):
    NormalList.append(i)

print(NormalList)
print("----------------------------")

List_comp = [ i for i in range (1,101) ]

print("List Comprehension ::",List_comp)
print("----------------------------")

#print Even Number

NormalList = []
for i in range(1,101):
    if i % 2 == 0:
        NormalList.append(i)

print(NormalList)
print("----------------------------")

List_comp = [ i for i in range (1,101) if i% 2 == 0]

print("List Comprehension of Even Number::",List_comp)
print("----------------------------")

