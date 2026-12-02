from models import Expense
from database import ExpenseDatabase
from exporter import export_to_csv
from exceptions import ExpenseTrackerError


def print_menu():
    print("\n=== Smart Expense Tracker ===")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total & Category Breakdown")
    print("4. Delete Expense")
    print("5. Export to CSV")
    print("6. Exit")


def add_expense_cli():
    try:
        amount = input("Enter amount: ").strip()
        category = input("Enter category (e.g., Food, Transport, Utilities): ").strip()
        description = input("Enter description (optional): ").strip()
        date = input("Enter date (YYYY-MM-DD, press Enter for today): ").strip() or None

        expense = Expense(amount=amount, category=category, description=description, date=date)

        with ExpenseDatabase() as db:
            expense_id = db.add_expense(expense)

        print(f"Saved! Expense ID: {expense_id}")
    except (ValueError, ExpenseTrackerError) as e:
        print(f"Error: {e}")


def view_expenses_cli():
    with ExpenseDatabase() as db:
        expenses = db.get_all_expenses()

    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\nID  | Date       | Category      | Amount     | Description")
    print("-" * 65)
    for exp_id, amount, category, description, date in expenses:
        print(f"{exp_id:<3} | {date:<10} | {category:<13} | ₹{amount:>9.2f} | {description}")


def view_summary_cli():
    with ExpenseDatabase() as db:
        total = db.get_total_spending()
        breakdown = db.get_category_totals()

    print(f"\nTotal Spending: ₹{total:.2f}")
    if breakdown:
        print("\nCategory Breakdown:")
        for category, cat_total in breakdown:
            print(f"  - {category:<13}: ₹{cat_total:.2f}")


def delete_expense_cli():
    try:
        expense_id = int(input("Enter Expense ID to delete: ").strip())
        with ExpenseDatabase() as db:
            deleted = db.delete_expense(expense_id)

        if deleted:
            print(f"Expense ID {expense_id} deleted.")
        else:
            print(f"No expense found with ID {expense_id}.")
    except ValueError:
        print("Error: Please enter a valid numeric ID.")


def export_csv_cli():
    filename = input("Enter filename (press Enter for expenses_export.csv): ").strip()
    filename = filename or "expenses_export.csv"

    with ExpenseDatabase() as db:
        expenses = db.get_all_expenses()

    if not expenses:
        print("No expenses to export.")
        return

    saved_file = export_to_csv(expenses, filename)
    print(f"Exported {len(expenses)} expenses to {saved_file}")


def main():
    while True:
        print_menu()
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_expense_cli()
        elif choice == "2":
            view_expenses_cli()
        elif choice == "3":
            view_summary_cli()
        elif choice == "4":
            delete_expense_cli()
        elif choice == "5":
            export_csv_cli()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()