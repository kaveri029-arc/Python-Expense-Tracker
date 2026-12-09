
import csv
from datetime import datetime

file_name = "expenses.csv"


def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date!")
        return

    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty!")
        return

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

    except ValueError:
        print("Enter a valid amount!")
        return

    note = input("Enter note: ")

    with open(file_name, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, note])

    print("Expense added successfully!")


def view_expenses():
    try:
        with open(file_name, "r", newline="") as file:
            reader = csv.reader(file)

            print("\nDate | Category | Amount | Note")
            for row in reader:
                print(row)

    except FileNotFoundError:
        print("No expenses found!")


def filter_expenses():
    category = input("Enter category to filter: ").strip().lower()
    found = False

    try:
        with open(file_name, "r", newline="") as file:
            reader = csv.reader(file)

            for row in reader:
                if len(row) == 4 and row[1].lower() == category:
                    print(row)
                    found = True

        if not found:
            print("No expenses found in this category.")

    except FileNotFoundError:
        print("No expenses found!")


def category_summary():
    total = {}

    try:
        with open(file_name, "r", newline="") as file:
            reader = csv.reader(file)

            for row in reader:
                if len(row) == 4:
                    category = row[1]
                    amount = float(row[2])

                    total[category] = total.get(category, 0) + amount

        print("\nCategory Wise Total:")

        for category, amount in total.items():
            print(category, ":", round(amount, 2))

    except FileNotFoundError:
        print("No expenses found!")
    except ValueError:
        print("Invalid amount in CSV file!")


def main():
    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Filter Expenses")
        print("4. Category Summary")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            filter_expenses()
        elif choice == "4":
            category_summary()
        elif choice == "5":
            print("Thank you!")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
