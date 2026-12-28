import math
from datetime import date, datetime
from coding.expense import Expense


def ask_amount(): # Keeps asking until the user types a real amount above $0
    while True:
        text = input("Amount: $").strip().replace("$", "")
        try:
            amount = float(text)
        except ValueError:
            print("Please type a number, like 12.50")
            continue
        if not math.isfinite(amount) or amount <= 0:
            print("Please type an amount bigger than 0.")
            continue
        return round(amount, 2)


def ask_category(expenses): # Shows categories already used, then asks for one
    used = sorted({e.category for e in expenses})
    if used:
        print("Categories you've used:", ", ".join(used))
    while True:
        name = input("Category (like Food or Fun): ").strip().title()
        if name:
            return name
        print("Please type a category.")


def ask_date(): # Uses today's date if left blank, otherwise checks it's typed as YYYY-MM-DD
    today = date.today().isoformat()
    while True:
        text = input(f"Date (YYYY-MM-DD, press Enter for {today}): ").strip()
        if text == "":
            return today
        try:
            datetime.strptime(text, "%Y-%m-%d")
            return text
        except ValueError:
            print("Please use the format YYYY-MM-DD, like 2026-11-23")


def run(expenses): # The Add Expense screen
    print("\n--- Add Expense ---")
    amount = ask_amount()
    category = ask_category(expenses)
    expense_date = ask_date()
    note = input("Note (optional): ").strip()

    new_expense = Expense(amount, category, expense_date, note)
    expenses.append(new_expense)
    print(f"Added: {new_expense}")

