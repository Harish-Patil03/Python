
#Write into a file using append

with open("demofile.txt","a") as file:
    file.write("I am Tejas From DSDA !!!")

with open("demofile.txt","a") as file:
    file.write("And I am Student !!!")   

with open("demofile.txt","w") as file:
    file.write("Oops , File Content Deleted !!!")
    