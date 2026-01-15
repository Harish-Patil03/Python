
# Property	 Hetrogeneous	  Mutable	  Indeed	  Sequencial	   Allows Duplicates
# 
# List          Yes	            Yes	        Yes	         Yes	            Yes
# Set	        Yes             Yes	        No	         No	                No
# Tuple	        Yes	            No	        Yes	         Yes	            Yes
# Dict	        Yes	            Yes 	    Yes	         Yes	            Values – Yes
#                                                                           Keys- No



tup = (123,34,56,7,8,8)

print("IS DATA SET SEQUENTIAL ",tup)
print("------------------")
print("ITERATING SET USING FOR : ")
print("------------------")

for i in tup :
    print(i,end="           | ")
    print()
    print("------------------")

print("IS DATA SET INDEXED ",tup[2])

# tup.add(100)
# print("IS DATA SET SEQUENTIAL ",tup)
# tup.pop()
# print("IS DATA SET SEQUENTIAL ",tup)

