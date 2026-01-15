#### Logical Operators ####
#"and" : Both or All condotions are true then it returns true
#"or"  : One of the condition is true then it returns true
#"not" : True returns false and false returns true

#### GRADES ####
#A grade - 80 to 100
#B grade - 60 to 80
#C grade - 40 to 60
#D grade - 35 to 40
#F grade - below 35
#Invalid Marks - Above 100 And Below 0


marks = 111

if marks < 0 or marks > 100 :
    print("Invaild marks")
elif marks < 100 and marks > 80 :
    print(" A Grade")
elif marks < 80 and marks > 60 :
    print(" B Grade")
elif marks < 60 and marks > 40 :
    print(" C Grade")
elif marks < 40 and marks > 35 :
    print(" D Grade")
else :
    print("F Grade")