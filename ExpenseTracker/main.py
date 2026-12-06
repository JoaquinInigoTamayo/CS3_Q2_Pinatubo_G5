#Gumabon, Kzyra Margaux S.

from Tamayo import Expense
from Esdrelon import ExpenseTracker

tracker = ExpenseTracker()
while True:
    print("===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. Get Expense")
    print("3. Get All Expenses")
    print("4. Remove Expense")
    print("5. Count Expenses")
    print("6. Exit")
    print("")

    choice = input("Enter your choice: ")

    
    if choice == "1":
        print("")
        print("--- Add Expense ---")
        
        item = input("Enter item name: ")
        price = float(input("Enter price (PHP): "))
        amount = int(input("Enter quantity: "))
        category = input("Enter category: ")
        date = input("Enter date: ")
        expense = Expense(price, amount, item, date, category)
        tracker.add(expense)
        
        print("")   
        print("Expense successfully added!")
        
    elif choice == "2":
        print("")
        print("--- Get Expense ---")

        value = input("Enter item, category, or date: ")
        results = tracker.getBy(value)

        if results:
            print("")
            print("Expense(s) found:")
            for expense in results:
                print(expense)
        else:
            print("")
            print("No matching expense found.")

    elif choice == "3":
        print("")
        print("--- All Expenses ---")

        expenses = tracker.getAll()

        if expenses:
            for expense in expenses:
                print(expense)
                print("--------------------")
        else:
            print("")
            print("There are no recorded expenses.")

    elif choice == "4":
        print("")
        print("--- Remove Expense ---")

        value = input("Enter item, category, or date to remove: ")

        removed = tracker.removeBy(value)

        if removed:
            print("")
            print("Expense(s) successfully removed!")
        else:
            print("")
            print("No matching expense found.")

    elif choice == "5":
        print("")
        print("--- Expense Count ---")
        print("Total number of expenses:", tracker.count())

    elif choice == "6":
        print("")
        print("Thank you for using our Expense Tracker!")
        break

    else:
        print("")
        print("Invalid choice. Please try again.")

#note : the work is my own however i looked up a few tutorials and asked advice from others
