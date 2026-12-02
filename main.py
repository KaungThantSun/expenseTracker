import json
from datetime import datetime, timedelta

expenses = []
budgets = {}

def display_menu():
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add an expense")
    print("2. View all expenses")
    print("3. View total spending")
    print("4. View the largest expense")
    print("5. View spending by category")
    print("6. Delete an expense from the last 30 days")
    print("7. Edit an expense from the last 30 days")
    print("8. View monthly spending report")
    print("9. View monthly category report")
    print("10. Set monthly budget")
    print("11. Exit")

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
    check_budget_warning(date[:7])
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
    check_budget_warning(expense["date"][:7])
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

def save_budgets():
    with open("budgets.json", "w") as file:
        json.dump(budgets, file, indent=4)


def load_budgets():
    global budgets

    try:
        with open("budgets.json", "r") as file:
            budgets = json.load(file)

    except FileNotFoundError:
        budgets = {}

    except json.JSONDecodeError:
        budgets = {}

def get_month():
    while True:
        month = input("Enter month (YYYY-MM): ").strip()

        try:
            datetime.strptime(month, "%Y-%m")
            return month

        except ValueError:
            print("Invalid format. Use YYYY-MM, for example: 2026-09")

def get_expenses_for_month(month):
    return [
        expense for expense in expenses
        if expense["date"].startswith(month)
    ]

def calculate_month_total(month):
    month_expenses = get_expenses_for_month(month)

    total = 0
    for expense in month_expenses:
        total += expense["amount"]

    return total

def show_monthly_spending_report():
    month = get_month()
    month_expenses = get_expenses_for_month(month)

    if not month_expenses:
        print(f"\nNo expenses found for {month}.")
        return

    total = calculate_month_total(month)

    print(f"\n--- Monthly Spending Report: {month} ---")
    print(f"Number of expenses: {len(month_expenses)}")
    print(f"Total spending: {total:.2f} THB")

    check_budget_warning(month)

def show_monthly_category_report():
    month = get_month()
    month_expenses = get_expenses_for_month(month)

    if not month_expenses:
        print(f"\nNo expenses found for {month}.")
        return

    category_totals = {}

    for expense in month_expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount

    print(f"\n--- Category Report: {month} ---")
    print(f"{'Category':<20} {'Total (THB)':>15}")
    print("-" * 37)

    for category, total in category_totals.items():
        print(f"{category:<20} {total:>15.2f}")

def set_monthly_budget():
    month = get_month()

    while True:
        try:
            budget = float(input("Enter monthly budget (THB): ").strip())

            if budget > 0:
                break

            print("Budget must be greater than 0.")

        except ValueError:
            print("Please enter a valid number.")

    budgets[month] = budget
    save_budgets()

    print(f"\nBudget for {month} set to {budget:.2f} THB.")

    spent = calculate_month_total(month)
    remaining = budget - spent

    print(f"Current spending: {spent:.2f} THB")
    print(f"Remaining budget: {remaining:.2f} THB")

    check_budget_warning(month)

def check_budget_warning(month):
    if month not in budgets:
        return

    budget = budgets[month]
    total_spending = calculate_month_total(month)

    if total_spending >= budget:
        print("\nWARNING: You have reached or passed your monthly budget!")

        if total_spending > budget:
            over_budget = total_spending - budget
            print(f"You are over budget by {over_budget:.2f} THB.")


def main():

    load_expenses()
    load_budgets()

    while True:
        display_menu()
        choice = input("Choose an option (1–11): ").strip()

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
            show_monthly_spending_report()

        elif choice == "9":
            show_monthly_category_report()

        elif choice == "10":
            set_monthly_budget()

        elif choice == "11":
            print("Goodbye!")
            break
        
        else:
            print("Invalid option. Please enter a number from 1 to 11.")


if __name__ == "__main__":
    main()