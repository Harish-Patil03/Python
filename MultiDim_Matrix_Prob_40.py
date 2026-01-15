
#Write a program to sum all element
#Write a program to get sum of all row
#Write a program to get sum of all columns

Matrix = [[1,2,3],
          [4,5,6],
          [7,8,9]]

#OUTPUT
#Total sum = 45
#Column sum = [12,15,18]
#Row sum = [6,15,24]

sum = 0

for i in Matrix:
    for j in range(0,len(i)):
        sum = sum + i[j]
        print(i[j],"+" , sum)
print("Total sum is ", sum)

# #Row Sum

Rowsumlist = []
sum = 0

for i in Matrix:
    for j in i:
        sum = sum + j
    Rowsumlist.append(sum)
    sum = 0

print("Sum of Row :",Rowsumlist)

# Column sum

col_1_sum = 0
col_2_sum = 0
col_3_sum = 0
col_sum_list = []

for i in Matrix:
    for j in range(0,len(i)):
        if j == 0:
            col_1_sum = col_1_sum + i[j]
        elif j == 1:
            col_2_sum = col_2_sum + i[j]
        else :
            col_3_sum = col_3_sum + i[j]

col_sum_list.append(col_1_sum)
col_sum_list.append(col_2_sum)
col_sum_list.append(col_3_sum)

print("Column sum :",col_sum_list)
            

 