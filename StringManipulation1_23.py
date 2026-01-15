#String is A collection of characters

word = "Hello"
#print each character
for i in word :
    print(i)

cnt = 0
#Length of the word
for i in word:
    cnt = cnt + 1
print("Length of word ",word , "is:",cnt)

#Print capital words

word = "HeLlO"

for i in word:
    if ord(i) >= 65 and ord(i) <= 90:
        print(i)

#Count The capital words

word = "HeLlO"
cnt = 0
for i in word:
    if ord(i) >= 65 and ord(i) <= 90:
        cnt = cnt + 1
        print(i)
print("Count of capital alphabets is ",cnt)

#Print capital words

word = "HoLpPiNgE"

output = ""

for i in word :
    if ord(i) >= 65 and ord(i) <= 90:
        output = output + i
        print(output)

#Print of small words

word = "HoLpPiNgE"

output = ""

for i in word :
    if ord(i) >= 97 and ord(i) <= 122:
        output = output + i
        print(output)

#Count The Small words

word = "HoLpPiNgE"
cnt = 0
for i in word:
    if ord(i) >= 97 and ord(i) <= 122:
        cnt = cnt + 1
        print(i)
print("Count of small words is ",cnt)

#Print Reverse Word

word = "HoLpPiNgE"

output = ""

for i in word :
     output = i + output 
print(output)