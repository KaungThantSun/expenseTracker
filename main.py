import json
from datetime import datetime, timedelta

expenses = []

def display_menu():
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add an expense")
    print("2. View all expenses")
    print("3. View total spending")
    print("4. View the largest expense")
    print("5. View spending by category")
    print("6. Delete an expense from the last 30 days")
    print("7. Edit an expense from the last 30 days")
    print("8. Exit")

def add_expense():
    print("\n--- Add Expense ---")

    category = input("Enter category: ").strip()
    description = input("Enter description: ").strip()

    while True:
        try:
            amount = float(input("Enter amount: ").strip())

            if amount <= 0:
                print("Amount must be greater than 0.")
            else:
                break

        except ValueError:
            print("Invalid amount. Please enter a number, for example: 150.50")

    while True:
        date = input("Enter date (YYYY-MM-DD): ").strip()

        try:
            datetime.strptime(date,"%Y-%m-%d")
            break

        except ValueError:
            print("Invalid date. Use this format: YYYY-MM-DD")

    expense = {
        "category": category,
        "amount": amount,
        "description": description,
        "date": date
    }

    expenses.append(expense)
    save_expenses()
    print("Expense added successfully!")

def view_expenses():
    print("\n--- All Expenses ---")

    if not expenses:
        print("No expenses saved yet.")
        return

    print(f"{'No.':<5} {'Category':<15} {'Amount':<12} {'Date':<12} Description")
    print("-" * 70)

    for number, expense in enumerate(expenses, start=1):
        print(
            f"{number:<5} "
            f"{expense['category']:<15} "
            f"{expense['amount']:<12.2f} "
            f"{expense['date']:<12} "
            f"{expense['description']}"
        )

def show_total_spending():
    if not expenses:
        print("\nNo expenses saved yet.")
        return

    total = 0

    for expense in expenses:
        total += expense["amount"]

    print(f"\nTotal spending: {total:.2f} THB")

def show_largest_expense():
    if not expenses:
        print("\nNo expenses saved yet.")
        return

    largest_expense = expenses[0]

    for expense in expenses:
        if expense["amount"] > largest_expense["amount"]:
            largest_expense = expense

    print("\n--- Largest Expense ---")
    print(f"Category: {largest_expense['category']}")
    print(f"Description: {largest_expense['description']}")
    print(f"Amount: {largest_expense['amount']:.2f} THB")
    print(f"Date: {largest_expense['date']}")

def show_spending_by_category():
    if not expenses:
        print("\nNo expenses saved yet.")
        return

    category_totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount

    print("\n--- Spending by Category ---")
    print(f"{'Category':<20} {'Total (THB)':>15}")
    print("-" * 37)

    for category, total in category_totals.items():
        print(f"{category:<20} {total:>15.2f}")


def delete_expense():
    if not expenses:
        print("\nNo expenses saved yet.")
        return

    today = datetime.today().date()
    last_30_days = today - timedelta(days=30)

    recent_expenses = []

    for index, expense in enumerate(expenses):
        expense_date = datetime.strptime(expense["date"], "%Y-%m-%d").date()

        if last_30_days <= expense_date <= today:
            recent_expenses.append((index, expense))

    if not recent_expenses:
        print("\nNo expenses from the last 30 days can be deleted.")
        return

    print("\n--- Expenses from the Last 30 Days ---")
    print(f"{'No.':<5} {'Category':<15} {'Amount':<12} {'Date':<12} Description")
    print("-" * 70)

    for number, (index, expense) in enumerate(recent_expenses, start=1):
        print(
            f"{number:<5} "
            f"{expense['category']:<15} "
            f"{expense['amount']:<12.2f} "
            f"{expense['date']:<12} "
            f"{expense['description']}"
        )

    while True:
        try:
            number = int(input("\nEnter expense number to delete (0 to cancel): "))

            if number == 0:
                print("Delete cancelled.")
                return

            if 1 <= number <= len(recent_expenses):
                original_index, deleted_expense = recent_expenses[number - 1]

                expenses.pop(original_index)
                save_expenses()

                print(
                    f"Deleted: {deleted_expense['description']} "
                    f"({deleted_expense['amount']:.2f} THB)"
                )
                return

            print("Invalid number. Choose a number from the list.")

        except ValueError:
            print("Please enter a whole number.")
            

def edit_expense():
    if not expenses:
        print("\nNo expenses saved yet.")
        return

    today = datetime.today().date()
    last_30_days = today - timedelta(days=30)

    recent_expenses = []

    for index, expense in enumerate(expenses):
        expense_date = datetime.strptime(expense["date"], "%Y-%m-%d").date()

        if last_30_days <= expense_date <= today:
            recent_expenses.append((index, expense))

    if not recent_expenses:
        print("\nNo expenses from the last 30 days can be edited.")
        return

    print("\n--- Expenses from the Last 30 Days ---")
    print(f"{'No.':<5} {'Category':<15} {'Amount':<12} {'Date':<12} Description")
    print("-" * 70)

    for number, (index, expense) in enumerate(recent_expenses, start=1):
        print(
            f"{number:<5} "
            f"{expense['category']:<15} "
            f"{expense['amount']:<12.2f} "
            f"{expense['date']:<12} "
            f"{expense['description']}"
        )

    while True:
        try:
            number = int(input("\nEnter expense number to edit (0 to cancel): "))

            if number == 0:
                print("Edit cancelled.")
                return

            if 1 <= number <= len(recent_expenses):
                original_index, expense = recent_expenses[number - 1]
                break

            print("Invalid number. Choose a number from the list.")

        except ValueError:
            print("Please enter a whole number.")

    print("\nPress Enter to keep the current value.")

    new_category = input(f"Category [{expense['category']}]: ").strip()
    new_description = input(f"Description [{expense['description']}]: ").strip()

    while True:
        new_amount = input(f"Amount [{expense['amount']:.2f}]: ").strip()

        if new_amount == "":
            break

        try:
            new_amount = float(new_amount)

            if new_amount > 0:
                expense["amount"] = new_amount
                break

            print("Amount must be greater than 0.")

        except ValueError:
            print("Invalid amount. Please enter a number.")

    while True:
        new_date = input(
            f"Date [{expense['date']}] (YYYY-MM-DD): "
        ).strip()

        if new_date == "":
            break

        try:
            date_object = datetime.strptime(new_date, "%Y-%m-%d").date()

            if last_30_days <= date_object <= today:
                expense["date"] = new_date
                break

            print("Date must be within the last 30 days.")

        except ValueError:
            print("Invalid date. Use this format: YYYY-MM-DD")

    if new_category != "":
        expense["category"] = new_category

    if new_description != "":
        expense["description"] = new_description

    save_expenses()
    print("Expense updated successfully!")


def save_expenses():
    with open("expenses.json", "w") as file:
        json.dump(expenses, file, indent=4)

def load_expenses():
    global expenses
    try:
        with open("expenses.json", "r") as file:
            expenses = json.load(file)

    except FileNotFoundError:
        expenses = []

    except json.JSONDecodeError:
        print("Warning: expenses.json has invalid data.")
        expenses = []

    
def main():

    load_expenses()

    while True:
        display_menu()
        choice = input("Choose an option (1–8): ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            show_total_spending()

        elif choice == "4":
            show_largest_expense()

        elif choice == "5":
            show_spending_by_category()

        elif choice == "6":
            delete_expense()

        elif choice == "7":
            edit_expense()

        elif choice == "8":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()