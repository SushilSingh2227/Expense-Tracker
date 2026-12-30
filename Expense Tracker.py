
import csv
from datetime import datetime
from collections import defaultdict

expenses = []


def get_expense():
    """Get and validate expense details."""
    while True:
        date = input("Enter date (YYYY-MM-DD): ")
        try:
            datetime.strptime(date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date! Use YYYY-MM-DD.")

    category = input("Enter category: ").strip()
    while not category:
        print("Category cannot be empty.")
        category = input("Enter category: ").strip()

    while True:
        try:
            amount = float(input("Enter amount: "))
            if amount <= 0:
                print("Amount must be greater than zero.")
            else:
                break
        except ValueError:
            print("Enter a valid amount.")

    return {
        "date": date,
        "category": category,
        "amount": amount
    }


def calculate_totals(expenses):
    """Calculate spending by category."""
    totals = defaultdict(float)

    for expense in expenses:
        totals[expense["category"]] += expense["amount"]

    return totals


def save_to_csv(expenses):
    """Save expenses to a CSV file."""
    with open("expenses.csv", "w", newline="") as file:
        fields = ["date", "category", "amount"]
        writer = csv.DictWriter(file, fieldnames=fields)

        writer.writeheader()
        writer.writerows(expenses)

    print("\nExpenses saved to expenses.csv")


def main():
    print("===== EXPENSE TRACKER =====")

    while True:
        expenses.append(get_expense())

        choice = input("\nAdd another expense? (y/n): ").lower()
        if choice != "y":
            break

    totals = calculate_totals(expenses)

    print("\n===== CATEGORY TOTALS =====")
    for category, total in totals.items():
        print(f"{category}: ₹{total:.2f}")

    save_to_csv(expenses)


if __name__ == "__main__":
    main()
