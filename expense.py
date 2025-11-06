
import matplotlib.pyplot as plt
print("Matplotlib installed successfully! ✅")



from function import create_table, add_expense, fetch_expenses, delete_expense, show_expense_chart, show_summary

def main():
    create_table()
    while True:
        print("\n--- Personal Expense Tracker ---")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Show Expense Chart")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            date = input("Enter date (YYYY-MM-DD): ")
            category = input("Enter category: ")
            amount = float(input("Enter amount: "))
            description = input("Enter description: ")
            add_expense(date, category, amount, description)
            print("✅ Expense added successfully!")

        elif choice == "2":
            df = fetch_expenses()
            print(df)

        elif choice == "3":
            show_expense_chart()

        elif choice == "4":
            print("Exiting...")
            break

        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()
