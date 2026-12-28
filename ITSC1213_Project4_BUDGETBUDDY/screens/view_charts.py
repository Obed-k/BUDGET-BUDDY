from coding.charts import show_category_pie, show_budget_vs_spent, show_spending_over_time
from coding.tracker import filter_by_month


def pick_month(expenses): # Lets the user chart one month, or press Enter for everything
    month = input("Month to chart (YYYY-MM, or press Enter for all): ").strip()
    if month == "":
        return expenses
    chosen = filter_by_month(expenses, month)
    if len(chosen) == 0:
        print(f"No expenses found for {month}.")
    return chosen


def run(expenses, budget): # The Charts screen
    while True:
        print("\n--- Charts ---")
        print("1. Spending by category (pie)")
        print("2. Budget vs. spent (bar)")
        print("3. Spending over time (line)")
        print("4. Back to home")
        choice = input("Choose 1-4: ").strip()

        if choice in ("1", "2", "3") and len(expenses) == 0:
            print("Add some expenses first, then come back for charts.")
            continue

        if choice == "1":
            show_category_pie(pick_month(expenses))

        elif choice == "2":
            if len(budget.limits) == 0:
                print("No budgets set yet. Use 'Set a budget' on the home menu first.")
                continue
            show_budget_vs_spent(pick_month(expenses), budget.limits)

        elif choice == "3":
            show_spending_over_time(pick_month(expenses))

        elif choice == "4":
            return

        else:
            print("Please choose a number from 1 to 4.")