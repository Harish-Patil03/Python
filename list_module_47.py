
#Sum of all numbers in a list
#Maximum numbers in a list
#Minimun number in a list
#Sum of max and min
#Sort the list
#Reverse the list - do not use inbuilt function

#Sum of all numbers in a list
def sum_list(yadi):
    sum = 0
    for i in yadi:
        sum = sum + i
    return sum

def max_list(yadi):
    max = yadi[0]
    for i in yadi:
        if max < i:
            max = i
    return max

def min_list(yadi):
    min = yadi[0]
    for i in yadi:
        if min > i:
            min = i
    return min  

def sum_min_max(yadi):
    min = min_list(yadi)
    max = max_list(yadi)

    sum = min + max
    return sum

def reversed(yadi):
    new_yadi = []
    for i in range(len(yadi),-1,-1):
        new_yadi.append(yadi[i])

    return new_yadi

