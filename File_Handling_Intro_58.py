
# File Handling Permissions

# File Handling refers to a process of operations performed on file
# such as Creating, Opening, Reading, Writing and closing using 
# Programming Interface

# Permission Required for a files
# Read
# Write
# Execute

# open function 

# Modes : read          - "r"
#       : read binary   - "rb"
#       : read Write - "r+"
#       : read binary Write - "rb+"
#       : Write - "w"
#       : Write binary - "wb"
#       : Write read mode - "w+"
#       : append - "a"

# Close function


def main():

    file = open("gradesop.txt","r")
    content = file.read()
    print(content)
    print("------------------------------")

    with open("abc.txt","r") as f:
        print(f.readlines())


if __name__ == "__main__":
    main()

