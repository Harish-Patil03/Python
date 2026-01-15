
# Filter out even numbers
# square the list of even numbers
# addition of all squared numbers

from functools import reduce

data = [7,11,18,14,15,16,171,19,20,
        99,98,96,67,76,44,54,64,24,
        101,999,1111,95,65,43]

def is_even(n):
    return n % 2 == 0

def suqre(n):
    return n * n

def add(x,y):
    return x + y

even_numbers = filter(is_even , data)

squared_numbers = map(suqre,even_numbers)

result = reduce(add,squared_numbers)
print(result)

