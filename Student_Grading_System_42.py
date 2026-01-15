
# 1.) Add Student
# 2.) Calculate AVG student Marks
# 3.) Display Toppers
# 4.) Display All Students

# Part 1 => Keep program running
# Part 2 => ADD Student
# Part 3 => Calculate Avg
# Part 4 => Display Topper
# Part 5 => Display All
# Part 6 => End


print("-----Welcome to Student Grading System-------")
print("Please Choose one of the Follwing Option :")
print("     1. Add Student.")
print("     2. Calculate and Dispay Average Student Marks.  ")
print("     3. Display Topper. ")
print("     4. Display All Students ")
print("     5. Exit")
print()

Student_data = dict()
distinct_student_id = set()


while True:

    option = int(input("Enter Your Choice :"))
    if option == 1:
        Student_id = int(input("Enter Student id :"))
        if Student_id in distinct_student_id:
            print("Enter Student id , Already Exists Please Try Again")
            continue
        else :
            distinct_student_id.add(Student_id)
            Student_name = input("Enter Student Name :")
            Student_age = int(input("Enter Student Age :"))
            Student_marks_string = (input("Enter Student Marks Comma Seprated :"))
            student_Marks = [int(mark.strip()) for mark in Student_marks_string.split(",")]

            individual_stud = dict()
            individual_stud["Name"] = Student_name
            individual_stud["Age"] = Student_age
            individual_stud["Marks"] = student_Marks

            Student_data[Student_id] = individual_stud

            print()
            print("Student Data for ID ",Student_id, "Is Added Successfully !!!")
            print()

    elif option == 2:
        if len(Student_data)== 0:
            print("No Student Data Found")
        else:
            total = 0
            for sid in Student_data:
                total = total + sum(Student_data[sid]["Marks"])

            student_count = len(Student_data)

            class_average = round(total / student_count , 2)

            print("Average Score of the class is :",class_average)


    elif option == 3:
        if len(Student_data)== 0:
            print("------No Student Data Found-------")
        print("-------Topper of the class-------")
        if Student_data is None:
            print("No Student Data Found !!! Please Insert Data !!!")
        else:
            max_marks = -1
            topper_id = None
            for sid in Student_data:
                total = sum(Student_data[sid]["Marks"])
                if total > max_marks:
                    max_marks = total
                    topper_id = sid 

            print("Topper of the Class is : ",topper_id , "With Name :",Student_data[topper_id]["Name"],"And Marks :",Student_data[topper_id]["Marks"])
            print()
    elif option == 4:
        if len(Student_data)== 0:
            print("------No Student Data Found-------")
        print("-----------Student Database------------")
        for std_id, student_info in Student_data.items():
            print("Student ID :",std_id)
            for key , value in student_info.items():
                print("Student",key , " :",value)

            print()
            print("----------------------------------------")
            print()

    elif option == 5:
        break
    else:
        print("------Invalid-------")
        print("Please Choose one of the Follwing Option :")
        print("     1. Add Student.")
        print("     2. Calculate and Dispay Average Student Marks.  ")
        print("     3. Display Topper. ")
        print("     4. Display All Students ")
        print("     5. Exit")

print("Thank you ! for using DSDA Student Grading System ,GoodBye ")



