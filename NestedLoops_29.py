
#                   *
#               *   *
#           *   *   *
#       *   *   *   *
#   *   *   *   *   *

N = 5

for i in range(1,N+1):
    print("     "*int(N-i),"    *"*i)

print()


#                       *
#                   *   *   *
#               *   *   *   *   *
#           *   *   *   *   *   *   *
#       *   *   *   *   *   *   *   *   *
#   *   *   *   *   *   *   *   *   *   *   *


rows = 6

for i in range(rows):
    for j in range (rows - i - 1):
        print(" ", end=" ")
    for j in range(2 * i + 1):
        print(" *",end="")
    print()


#               *
#           *   *   *
#       *   *   *   *   *
#   *   *   *   *   *   *   *
#       *   *   *   *   *
#           *   *   *
#               *


rows = 4

#upper part

for i in range(rows):
    for j in range (rows - i - 1):
        print(" ", end=" ")
    for j in range(2 * i + 1):
            print("*",end=" ")
    print()

#lower part



