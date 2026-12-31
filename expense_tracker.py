import csv

expenses = []

try:
    with open("expenses.csv", newline="") as file:
        for row in csv.DictReader(file):
            # CSV files store only text, so turn the amount back into a number
            expense = {"Amount": float(row["Amount"]), "Category": row["Category"], "Note": row["Note"]}
            expenses.append(expense)
except FileNotFoundError:
    print('No saved expenses yet')

userOption = 0

while userOption != 4:
    try:
        print('1. Add Expense')
        print('2. Show Expenses')
        print('3. Totals by Category')
        print('4. Quit')
        userOption = int(input('Please Select any one option : '))

        if userOption == 1:
            try:
                inputAmount = float(input('Please Enter the Amount:'))
                inputCategory = input('Please Enter the Category:').strip().title()
                inputNote = input('Please Enter the Note:')
                expenses.append({"Amount": inputAmount, "Category": inputCategory, "Note": inputNote})

                # Save after every expense, so nothing is lost if the window is closed
                with open("expenses.csv", "w", newline="") as file:
                    writer = csv.DictWriter(file, fieldnames=["Amount", "Category", "Note"])
                    writer.writeheader()
                    writer.writerows(expenses)
            except ValueError:
                print('Amount must be a number')

        elif userOption == 2:
            if len(expenses) == 0:
                print('No expenses yet')
            for expense in expenses:
                print(f"{expense['Amount']:.2f} - {expense['Category']} - {expense['Note']}")

        elif userOption == 3:
            if len(expenses) == 0:
                print('No expenses yet')
            categoryTotals = {}
            for expense in expenses:
                category = expense['Category']
                if category in categoryTotals:
                    categoryTotals[category] = categoryTotals[category] + expense['Amount']
                else:
                    categoryTotals[category] = expense['Amount']

            for category, total in categoryTotals.items():
                print(f"{category} : {total:.2f}")

        elif userOption == 4:
            print('End')

        else:
            print('Please choose an option from 1 to 4')

    except ValueError:
        print('Please type a number from 1 to 4')
