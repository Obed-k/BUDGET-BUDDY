from coding.tracker import (
    sort_by_date, sort_by_amount, filter_by_category,
    filter_by_month, get_total_spent, get_average, get_biggest_expense
)


def print_table(expenses): # Prints expenses in lined up columns with a total at the bottom
    if len(expenses) == 0:
        print("No expenses to show.")
        return

    print(f"\n{'Date':<12}{'Category':<15}{'Amount':>10}   Note")
    print("-" * 50)
    for e in expenses:
        print(f"{e.date:<12}{e.category:<15}${e.amount:>9.2f}   {e.note}")
    print("-" * 50)
    print(f"{len(expenses)} expenses, total ${get_total_spent(expenses):.2f}")

def print_stats(expenses): # Shows total, average, and biggest expense
    if len(expenses) == 0:
        print("No expenses yet.")
        return
    biggest = get_biggest_expense(expenses)
    print(f"\nTotal spent:     ${get_total_spent(expenses):.2f}")
    print(f"Average expense: ${get_average(expenses):.2f}")
    print(f"Biggest expense: {biggest}")


def run(expenses): # The View Expenses screen
    while True:
        print("\n--- View Expenses ---")
        print("1. Show all (newest first)")
        print("2. Show biggest first")
        print("3. Filter by category")
        print("4. Filter by month")
        print("5. Quick stats")
        print("6. Back to home")
        choice = input("Choose 1-6: ").strip()

        if choice == "1":
            print_table(sort_by_date(expenses))

        elif choice == "2":
            print_table(sort_by_amount(expenses))

        elif choice == "3":
            category = input("Category: ").strip().title()
            print_table(sort_by_date(filter_by_category(expenses, category)))

        elif choice == "4":
            month = input("Month (YYYY-MM, like 2026-11): ").strip()
            print_table(sort_by_date(filter_by_month(expenses, month)))

        elif choice == "5":
            print_stats(expenses)

        elif choice == "6":
            return

        else:
            print("Please choose a number from 1 to 6.")
