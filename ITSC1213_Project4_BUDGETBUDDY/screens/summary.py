from datetime import date
from coding.tracker import filter_by_month, get_category_totals, get_total_spent
from coding.budget_menu import ask_category, ask_amount


def pick_month(): # Asks which month to look at, using this month if left blank
    this_month = date.today().strftime("%Y-%m")
    month = input(f"Month (YYYY-MM, press Enter for {this_month}): ").strip()
    if month == "":
        return this_month
    return month


def show_summary(expenses, budget): # Shows spending vs. budget for each category in one month
    month = pick_month()
    month_expenses = filter_by_month(expenses, month)
    totals = get_category_totals(month_expenses)
    report = budget.check_all(totals)

    if len(report) == 0:
        print(f"Nothing to show for {month}. Add expenses or set a budget first.")
        return

    print(f"\nSummary for {month}")
    print(f"{'Category':<15}{'Spent':>10}{'Limit':>10}{'Used':>8}{'Left':>10}   Status")
    print("-" * 65)
    for category in sorted(report):
        info = report[category]
        spent = f"${info['spent']:.2f}"
        if info["limit"] is None:
            limit, used, left = "none", "-", "-"
        else:
            limit = f"${info['limit']:.2f}"
            used = f"{info['percent']:.0f}%"
            if info["remaining"] < 0:
                left = f"-${abs(info['remaining']):.2f}"
            else:
                left = f"${info['remaining']:.2f}"
        print(f"{category:<15}{spent:>10}{limit:>10}{used:>8}{left:>10}   {info['status']}")
    print("-" * 65)
    print(f"Total spent in {month}: ${get_total_spent(month_expenses):.2f}")

    messages = budget.warnings(totals)
    if messages:
        print("\n⚠️  Warnings:")
        for m in messages:
            print("  " + m)
    else:
        print("\nNo warnings. You're within budget!")

# Checks how a possible purchase would affect this month's budget
def can_i_afford(expenses, budget):
    category = ask_category()
    price = ask_amount(f"How much is the {category} purchase? $")

    limit = budget.get_budget(category)
    if limit is None:
        print(f"{category} has no budget, so there's nothing to compare it to.")
        return

    this_month = date.today().strftime("%Y-%m")
    month_expenses = filter_by_month(expenses, this_month)
    spent = get_category_totals(month_expenses).get(category, 0)
    left_after = budget.remaining(category, spent + price)

    print(f"\nSpent on {category} this month: ${spent:.2f} of ${limit:.2f}")
    if left_after >= 0:
        print(f"✅ Yes! You'd still have ${left_after:.2f} left for {category}.")
    else:
        print(f"❌ No. That would put you ${abs(left_after):.2f} over your {category} budget.")


def run(expenses, budget): # The Monthly Summary screen
    while True:
        print("\n--- Monthly Summary ---")
        print("1. Show summary and warnings")
        print("2. Can I afford this?")
        print("3. Back to home")
        choice = input("Choose 1-3: ").strip()

        if choice == "1":
            show_summary(expenses, budget)
        elif choice == "2":
            can_i_afford(expenses, budget)
        elif choice == "3":
            return
        else:
            print("Please choose 1, 2, or 3.")

