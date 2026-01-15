#List Function

lis = []

#Add an element into list at the end
#Use append function

lis.append("A")
lis.append("B")
lis.append("C")
lis.append("D")
lis.append("E")
lis.append("D")

print(lis)

#To remove element in a list
#Use remove function
#Remove function deletes first appearance of the element

lis.remove("D")
print(lis)  

#Use pop function
#Pop fumction Deletes the element at given indexed

lis.pop(4)
print(lis)

#Update element in a list
#We need
lis[3] = "D"
print(lis)
