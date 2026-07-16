import csv
from datetime import datetime

expenses = []

def save_expenses():
    with open("expenses.csv" , "w" , newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Amount", "Category", "Description", "Date"])
        for expense in expenses:
            writer.writerow(
                [
                    expense["amount"],
                    expense["category"],
                    expense["description"],
                    expense["date"]
                ]
            )


def load_expenses():
    global expenses
    try:
        with open("expenses.csv" , "r" , newline="") as file:
            reader = csv.reader(file)
            next(reader)
            expenses = []
            for row in reader:
                expense = {
                    "amount": float(row[0]),
                    "category": row[1],
                    "description": row[2],
                    "date": row[3]
                }
                expenses.append(expense)
    
    except FileNotFoundError:
        expenses = []

def add_expense():
    amount = float(input("Enter the amount: "))
    category = input("Enter the Category: ")
    description = input("Enter the Description: ")
    date = datetime.now().strftime("%d-%m-%Y")
    expense = {
        "amount" : amount ,
        "category" : category ,
        "description" : description ,
        "date" : date
    }
    expenses.append(expense)
    save_expenses()
    print("Expense Added Successfully")

def sort_expenses():
    if len(expenses) == 0:
        print("No Expenses Found!")
        return

    expenses.sort(key=lambda expense: expense["date"])

    print("Expenses Sorted Successfully!\n")
    view_expenses()


def view_expenses():
    if(len(expenses) == 0):
        print("No Expense Found")
    else:
        for index,expense in enumerate(expenses , start=1):
            print(f"Expense #{index}")
            print()
            print(f"Amount: {expense['amount']}")
            print(f"Category: {expense['category']}")
            print(f"Description: {expense['description']}")
            print(f"Date: {expense['date']}")
            print("--------------------------")


def search_category():
    search = input("Enter Category To Search: ").lower()
    found = False
    for index,expense in enumerate(expenses , start=1):
        if(search == expense['category'].lower()):
            print(f"Expense #{index}")
            print()
            print(f"Amount: {expense['amount']}")
            print(f"Category: {expense['category']}")
            print(f"Description: {expense['description']}")
            print("--------------------------")
            found = True
    if found == False:
        print("No Expense Found In This Category")    


def delete_expense():
    view_expenses()
    if(len(expenses) == 0):
        print("Expense Is Empty")
        return
    
    expense_id = int(input("Enter the Expense ID To Delete: "))
    index = expense_id - 1
    if(index >= 0 and index < len(expenses) ):
        expenses.pop(index)
        save_expenses()
        print("Expense Deleted Successfully")
        
    else:
        print("Invalid Expense ID!")


def total_expenses():
    total = 0;
    for expense in expenses:
        total+=expense['amount']

    print(f"Total Expense : {total}")
          

def monthly_summary():
    month = (input("Enter Month(MM): "))
    total = 0
    found = False
    for index,expense in enumerate(expenses,start=1):
        if(month == expense['date'][3:5]):
            print(f"Expense #{index}")
            print()
            print(f"Amount: {expense['amount']}")
            print(f"Category: {expense['category']}")
            print(f"Description: {expense['description']}")
            print(f"Date: {expense['date']}")
            print()
            total += expense['amount']
            found = True
    if found :
        print("--------------------------")
        print(f"Total Monthly Expense: {total}")
        print("--------------------------")
    else :
        print("No Expense Found!")



load_expenses()

while True:
    print("=====================")
    print("EXPENSE TRACKER")
    print("=====================")
    print()
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Search Category")
    print("4. Delete Expense")
    print("5. Monthly Summary")
    print("6. Total Expenses")
    print("7. Sort Expenses")
    print("8. Exit")

    choice = (input("Enter Your Choice: "))
    
    if(choice == "1"):
        add_expense()

    elif(choice == "2"):
        view_expenses()

    elif(choice == "3"):
        search_category()

    elif(choice == "4"):
        delete_expense()

    elif(choice == "5"):
        monthly_summary()

    elif(choice == "6"):
        total_expenses()

    elif(choice == "7"):
        sort_expenses()

    elif(choice == "8"):
        print("Thank You For Using Expense Tracker")
        break

    else:
        print("Invalid Choice")
