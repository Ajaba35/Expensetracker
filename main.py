from expenses.tracker import add_expense, list_expenses, summary_by_category, filter_expenses_by_date, save_expenses, load_expenses
from datetime import datetime

def main():
    expenses = []  
    expenses = load_expenses()

    while True:
        print("\n==== Expense Tracker ====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Summary by Category")
        print("4. Filter Expenses by Date")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            while True:
                amt_input = input("Enter amount: ")
                try:
                    amount = float(amt_input)
                    if amount <= 0:
                        print("Amount must be positive. Try again.")
                        continue
                    break
                except ValueError:
                    print("Invalid number. Try again.")

            while True:
                category = input("Enter category: ").strip()
                if category:
                    break
                print("Category cannot be empty. Try again.")

            description = input("Enter description: ")

            while True:
                date_input = input("Enter date (YYYY-MM-DD): ").strip()
                try:
                    datetime.strptime(date_input, "%Y-%m-%d")
                    date = date_input
                    break
                except ValueError:
                    print("Invalid date format. Use YYYY-MM-DD.")

            expense = add_expense(expenses, amount, category, description, date)
            save_expenses(expenses)
            print("✅ Expense added:", expense)

        elif choice == "2":
            list_expenses(expenses)

        elif choice == "3":
            summary_by_category(expenses)

        elif choice == "4":
            start = input("Start date (YYYY-MM-DD) or leave empty: ")
            end = input("End date (YYYY-MM-DD) or leave empty: ")

            filtered = filter_expenses_by_date(expenses, start_date=start if start else None, end_date=end if end else None)
            list_expenses(filtered)


        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Option not implemented yet.")


if __name__ == "__main__":
    main()
