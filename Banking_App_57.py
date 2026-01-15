
#To - Do list
#   class - Banking_class
#   object
#   Create account - Saving , current , salary
#   Cash Deposit 
#   Cash Withdrawl
#   Loan - Calc SI , Calc EMI
#   FD   - Calc SI , Calc Projected Amt
#   Display Information
#   Close A/C


    # {
    #     Acc_No : {
    #         Account_Holder_Name : Val,
    #         Branch_Name : Val,
    #         IFSC_Code : Val,
    #         Account_Type : Val (Saving / Current),
    #         Account_Balance : Val
    #     }
    # }

import random

class Bank:
    Bank_Name = "MJ Co Op. Bank Ltd"
    ROI = 6.8
    Bank_Capital = 10000000

    global Acc_No_set
    Acc_No_set = set()

    global Cust_Data
    Cust_Data = dict()

    global branch_dict
    branch_dict = {
        1012001 : "Katraj",
        2012003 : "Dhayari",
        3012004 : "Karve Nagar",
        4012005 : "Chandani Chowk",
        5012006 : "Koregaon Park",
    }

    def __init__(self):
        print("------------ WELLCOME ---------------")
        print("------------ {self.Bank_Name} -------------")

    def Genrate_Accoun_Number(self):
        return random.randint(1000000,9999999)

    def create_Account(self):
        print("---------- ACCOUNT CREATION PORTAL -----------")
        print()
        Account_No = self.Genrate_Accoun_Number()
        if Account_No in Acc_No_set:
            Account_No = self.Genrate_Accoun_Number()
        else:
            print("Your Genrated Account No is :",Account_No)
            Acc_No_set.add(Account_No)
            print()

        individual_cust_dict = dict()

        cust_name = input("Enter customer name :")
        print()
        cust_acc_choice = int(input("""choose Account Type :
        Enter 1 - Savings Account 
        Enter 2 - Current Account 
        Enter Your Prefered Account Type : """))

        print()
        
        if cust_acc_choice == 1:
            cust_acc_type = "Savings"
        elif cust_acc_choice == 2:
            cust_acc_type = "Current"
        else:
            print("You have Entered Wrong Input Hence By default Savings Account Type is Selected")
            cust_acc_type = "Savings"

        branch_input = int(input("""Choose Your Nearest Branch : 
        Enter 1 - Katraj 
        Enter 2 - Dhayari 
        Enter 3 - Karve Nagar
        Enter 4 - Chandani Chowk
        Enter 5 - Koregaon Park
        Enter Your Prefered Branch : """ ))

        print()
        
        if branch_input == 1 :
            IFSC_code = 1012001
            branch = "Katraj"
        elif branch_input == 2 :
            IFSC_code = 2012003
            branch = "Dhayari" 
        elif branch_input == 3 :
            IFSC_code = 3012004
            branch = "Karve Nagar"
        elif branch_input == 4 :
            IFSC_code = 4012005
            branch = "Chandani Chowk"
        elif branch_input == 5 :
            IFSC_code = 5012006
            branch = "Koregaon Park"
        else:
            print("Unfortunately ! , You have selected wrong input hence head Branch Koregaon Park Is Selected")
            IFSC_code = 5012006
            branch = "Koregaon Park"

        Account_Balance = 0

        individual_cust_dict["Account_Holder_Name"] = cust_name
        individual_cust_dict["Account_Type"] = cust_acc_type
        individual_cust_dict["Branch"] = branch
        individual_cust_dict["IFSC_CODE"] = IFSC_code
        individual_cust_dict["Account_Balance"] = Account_Balance

        Cust_Data[Account_No] = individual_cust_dict
        print()

    def Deposit_Amount(self):
        print("---------- AMOUNT DEPOSITE DEPARTMENT -----------")
        print()
        Account_No = int(input("Enter Your Account No :"))

        if Account_No not in Acc_No_set:
            print("Entered The Wrong Account Number , Please Try Again !!!")

        else:
            current_cust_data = Cust_Data.get(Account_No)
            Depo_amt = int(input("Enter The Amount You Wish To Deposite :"))

            current_cust_data.update({"Account_Balance":Depo_amt})
            print(f"Amount {Depo_amt} is Successfully Deposited into Account {Account_No} !!!")
            
        print()

    def Withdraw_Amount(self):
        print("---------- AMOUNT WITHDRAWAL DEPARTMENT -----------")
        print()
        Account_No = int(input("Enter Your Account No :"))

        if Account_No not in Acc_No_set:
            print("Entered The Wrong Account Number , Please Try Again !!!")

        else:
            current_cust_data = Cust_Data.get(Account_No)
            print()
            print("Your Current Account Balance Is :",current_cust_data["Account_Balance"])
            print()
            Withdraw_amt = int(input("Enter The Amount You Wish To Withdraw :"))
            if Withdraw_amt > current_cust_data["Account_Balance"]:
                print("   INSUFFICIENT BALANCE !!!")
                print("   PLEASE TRY AGAIN !!!")
            else:
                current_cust_data.update({"Account_Balance":current_cust_data["Account_Balance"] - Withdraw_amt})
                print(f"Amount {Withdraw_amt} is Successfully Withdrawn into Account {Account_No} !!!")
                print()
                print("Your Current Account Balance is : ",current_cust_data["Account_Balance"])

            print()

    def Calculate_SI(self,principle,Tenure):
        SI = 0
        # SI = (Principle * self.ROI * Time in years ) / 100
        SI = (principle * self.ROI * Tenure) / 100

        return SI


    def Calculate_EMI(self):
        print("---------- LOAN DEPARTMENT -----------")
        print()
        principle = int(input("Enter THE Loan Amount :"))
        if principle > self.Bank_Capital:
            print("Requested Amount Exceed Bank Funds !!!")
        else:
            Tenure = int(input("Enter Tenure of the loan in Years :"))

            Simple_Intrest = self.Calculate_SI(principle , Tenure)

            TotalAmt = principle + Simple_Intrest

            Emi = TotalAmt /(12*Tenure)

            print("EMI foe Loan Amount will be :",Emi)

        print()

    def Display_ALL_Account_Info(self):
        print("---------- ALL ACCOUNT IN DATABASE -----------")
        print()
        print("-----------------------------------")
        print()
        for Account_No in Cust_Data:
            customer_info = Cust_Data.get(Account_No)

            print(f"Account No :",Account_No)
            for key in customer_info:
                print(f"The {key} : {customer_info[key]}")
            print()
            print("---------------------------------")
            print()


    def Display_Account_Info(self):
        print("---------- SEARCH ACCOUNT SECTION -----------")
        print()
        Account_No = int(input("Enter Your Account No :"))

        if Account_No not in Acc_No_set:
            print("Entered The Wrong Account Number , Please Try Again !!!")
        else:
            customer_info = Cust_Data.get(Account_No)

            print(f"The Account No :",Account_No)
            for i in customer_info:
                print(f"The {i}: {customer_info[i]}")
            
        print()

    def Calculate_Projected_FD_Amount(self):
        print("---------- FIXED DEPOSIT DEPARTMENT -----------")
        print()
        principle = int(input("Enter a Fixed Deposit Amount :"))

        Tenure = int(input("Enter Tenure of the loan in Years :"))

        Simple_Intrest = self.Calculate_SI(principle , Tenure)

        TotalAmt = principle + Simple_Intrest

        print(f"The Amount You Will receive after {Tenure} is {TotalAmt}")

        print()

    def Delete_Account(self):
        print("---------- ACCOUNT DELETED DEPARTMENT -----------")
        Account_No = int(input("Enter Your Account No :"))

        if Account_No not in Acc_No_set:
            print("Entered The Wrong Account Number , Please Try Again !!!")
        else:
            delete_choice = input("Do you really Wish to Delete ACCOUNT (Y/N)")
            if delete_choice == "Y" or delete_choice == "y":
                del Cust_Data[Account_No]
                print(f"Account {Account_No} Process Completed Successfully !!!")
                print(f"Account {Account_No} is Deleted Successfully !!!")
                del Cust_Data[Account_No]
            else:
                print("Account Deleted Process Aborted !!!")


def main():
    obj = Bank()

    print("Please Choose One Of The Following Options :")
    print("        1. Add A Account.")
    print("        2. Deposit Amount Into Account.")
    print("        3. Withdraw Amount From Account.")
    print("        4. Calculate Loan EMI.")
    print("        5. Calculate Fixed Deposit Amount.")
    print("        6. Display All Account.")
    print("        7. Display Perticular Account.")
    print("        8. Delete Account.")
    print("        9. Exit")
    
    while True:
    
        option = int(input("Enter your choice : "))
        if option == 1 :
            obj.create_Account()

        elif option == 2 :
            obj.Calculate_EMI()

        elif option == 3 :
            obj.Deposit_Amount()

        elif option == 4 :
            obj.Withdraw_Amount()

        elif option == 5 :
            obj.Calculate_Projected_FD_Amount()

        elif option == 6 :
            obj.Display_ALL_Account_Info()

        elif option == 7 :
            obj.Display_Account_Info()

        elif option == 8 :
            obj.Delete_Account()

        elif option == 9 :
            del obj
            print(f"Thank You ! for using MJ Co Op. Bank ltd Application")
            break

        else:
            print("------Invalid Input-------")
            print("Please Choose One of the Following Options : ")
            print("     1. Add a Account.")
            print("     2. Deposit Amount Into Account.")
            print("     3. Withdraw Amount From Account.")
            print("     4. Calculate Loan EMI.  ")
            print("     5. Calculate Fixed Deposit Amount.  ")
            print("     6. Display All Account.    ")
            print("     7. Display Particular Account.  ")
            print("     8. Delete Account.  ")
            print("     9. Exit ")
    
if __name__ == "__main__":
    main()
