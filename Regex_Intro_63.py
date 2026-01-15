
#Regex - Regular Expression

#Regex - Regular Expression

import re

range = "[a-z][A-Z][0-9]"  # for range
startswith = "^A"
endswith = "A$"

regex = '[A-Za-z]{2,25}\s[A-Za-z]{2,25}'

string = "Meghsham"

if re.match(regex, string):
    print(True)
else:
    print(False)

    