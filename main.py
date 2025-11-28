# Expense Tracker Project 

expensesList = [] #list of expenses in form of dictionary 
print(" Welcome to Expense Tracker : ")

while True:
    print("====MENU====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Khrcha")
    print("4. Exit")

    choice= int(input("Please Enter Your Choice : "))

#ADD Expense
    if(choice == 1):
        date= input("Tell your expenses: ")
        category= input("Types of expenses (Food, Travel, Makeup, Books): ")
        description= input("Enter your details: ")
        amount= float(input("Enter the amount: "))

        expense= {
            "date": date,
            "category": category,
            "description": description,  
            "amount": amount
        }

        expensesList.append(expense)
        print(" \n Expense is added succesfully")

# 2. VIEW ALL EXPENSES 
    elif(choice == 2):
        if( len(expensesList)==0 ):
            print("No Expenses Added. Jao pehle khrcha karo. ")
        else:
           print("===== Total expense ======")
           count= 1
           for eachcost in expensesList:
                print(f"Kharcha Number {count} -> {eachcost["date"]}, {eachcost["category"]}, {eachcost["description"]}, {eachcost["amount"]} ")
                count= count+1

# 3. View TOtal Spending 
    elif(choice == 3):
        total= 0
        for eachcost in expensesList:
            total = total + eachcost["amount"]

        print("\n TOTAL COST = ", total)

#4. EXIT 
    elif(choice == 4):
        print("THANK YOU USING OUR SYSTEM")
        break

    else:
        print("INVALID CHOICE. TRY AGAIN")