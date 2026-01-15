
# Property	 Hetrogeneous	  Mutable	  Indeed	  Sequencial	   Allows Duplicates
# 
# List          Yes	            Yes	        Yes	         Yes	            Yes
# Set	        Yes             Yes	        No	         No	                No
# Tuple	        Yes	            No	        Yes	         Yes	            Yes
# Dict	        Yes	            Yes 	    Yes	         Yes	            Values – Yes
#                                                                           Keys- No



sit = {123,34,56,7,8,8}

print("IS DATA SET SEQUENTIAL ",sit)
print("------------------")
print("ITERATING SET USING FOR : ")
print("------------------")

for i in sit :
    print(i,end="           | ")
    print()
    print("------------------")

#print("IS DATA SET INDEXED ",sit[2])

sit.add(100)
print("IS DATA SET SEQUENTIAL ",sit)
sit.pop()
print("IS DATA SET SEQUENTIAL ",sit)

