# Continue
# Break
# Pass

print("before loop")

word = (" Hello I am Tejas")
for i in word:
    print("Not a ",i)
    if i == "a":
        print(i)
        break

for i in range(0,20):
    if i % 2 == 0 :
        continue

    print(i)

for i in range(0,5):
    pass

print("After Loop")