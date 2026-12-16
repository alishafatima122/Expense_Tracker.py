#========================================================
# Expense Tracker
# Langauge : Python
#========================================================
import math
import sys

# the biggest amount one expense can have, so the list and total stay readable
MAX_AMOUNT = 1000000000

expenses = []

try:
    with open("expenses.txt", "r") as file:
        for line in file:
            # skip empty lines so they don't crash the program
            if line.strip() == "":
                continue
# rsplit splits from the right side, and 1 means split only once,
# so a name with a dash like phone-case-100 becomes ("phone-case", "100")
            # split would split from the left side and give ("phone", "case-100")
            # a broken line (for example typed into the file by hand) is skipped instead of crashing
            try:
                item, amount = line.strip().rsplit("-", 1)
                amount = float(amount)
                if math.isnan(amount) or math.isinf(amount):
                    continue
                expenses.append((item, amount))
            except ValueError:
                continue
except FileNotFoundError:
    pass

print("======== Expense Tracker ========")
print("Welcome to the Expense Tracker!")
print("You can track your expenses and view your spending habits.")
print("Let's get started!")
print("=================================")

# Ctrl-D (end of input) makes input() raise EOFError,
# so we catch it and close the program nicely instead of crashing
def get_input(prompt):
    try:
        return input(prompt)
    except EOFError:
        print("\nGoodbye!")
        sys.exit()

while True:  
    print("\nPlease select an option:")  
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Clear Expenses")
    print("5. Exit")
    choice = get_input("Enter your choice: ")

    if choice == "1":
        items = get_input("Enter the item name: ").strip()
        if items == "":
            print("Item name cannot be empty.")
            continue
        try:
            amount = float(get_input("Enter the amount spent: "))
            # float() also accepts "nan" and "inf", which are not real amounts
            if math.isnan(amount) or math.isinf(amount):
                print("Invalid input! Please enter a valid number for the amount.")
                continue
            if amount < 0:
                print("Amount cannot be negative. Please enter a valid amount.")
                continue
            if amount > MAX_AMOUNT:
                print("Amount is too large. Please enter a smaller amount.")
                continue
            # money only has cents, so keep 2 decimal places
            # this also stops a tiny amount like 0.00001 being saved as 1e-05,
            # which can't be read back from the file correctly
            amount = round(amount, 2)
            # a very big amount can make the total too large to show (inf)
            if math.isinf(sum(a for _, a in expenses) + amount):
                print("Amount is too large. Please enter a smaller amount.")
                continue
            expenses.append((items, amount))

            with open("expenses.txt", "a") as file:
                file.write(f"{items}-{amount}\n")
        except ValueError:
            print("Invalid input! Please enter a valid number for the amount.") 

    elif choice == "2":
        if len(expenses) == 0:
            print("No expenses recorded yet.")
        else:
          print("======== Your Expenses ========")
          for item, amount in expenses:
            # 2f is used to round off decimal to 2 decimal places 
            print(f"{item}: ${amount:.2f}")

    elif choice == "3":
        if len(expenses) == 0:
            print("No expenses recorded yet.")
        else:
           total = sum(amount for _, amount in expenses)
           print(f"=====Total Expenses=========")
           print(f"${total:.2f}")

    elif choice == "4":
            expenses.clear()
            print("All expenses cleared.")
            with open("expenses.txt", "w") as file:
              file.write("")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
            print("Invalid choice. Please try again.")
