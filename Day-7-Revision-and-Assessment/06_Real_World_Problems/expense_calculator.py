"""Calculate and display a daily expense summary."""

print("===== DAILY EXPENSE CALCULATOR =====")

food = float(input("Enter food expense: "))
transport = float(input("Enter transport expense: "))
shopping = float(input("Enter shopping expense: "))
other = float(input("Enter other expenses: "))

total_expense = food + transport + shopping + other

print("\n===== EXPENSE SUMMARY =====")
print("Food Expense:", food)
print("Transport Expense:", transport)
print("Shopping Expense:", shopping)
print("Other Expenses:", other)

print("-----------------------------")
print("Total Expense:", total_expense)
print("=============================")
