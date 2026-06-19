expenses = []

while True:
    print("\nExpense Tracker")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        name = input("Enter expense name: ")
        amount = float(input("Enter amount: "))
        expenses.append((name, amount))
        print("Expense added successfully!")

    elif choice == "2":
        if not expenses:
            print("No expenses recorded.")
        else:
            total = 0
            print("\nExpenses:")
            for name, amount in expenses:
                print(f"{name}: ₹{amount:.2f}")
                total += amount
            print(f"\nTotal Expense: ₹{total:.2f}")

    elif choice == "3":
        print("Exiting Expense Tracker.")
        break

    else:
        print("Invalid choice. Please try again.")