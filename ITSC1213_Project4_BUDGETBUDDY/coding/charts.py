import matplotlib.pyplot as plt
from coding.tracker import get_category_totals

def show_category_pie(expenses): # Shows what percent of spending went to each category
    totals = get_category_totals(expenses)
    if len(totals) == 0:
        print("No expenses to chart yet.")
        return
    plt.pie(totals.values(), labels=totals.keys(), autopct="%1.0f%%")
    plt.title("Spending by Category")
    plt.show()


def show_budget_vs_spent(expenses, limits): # Compares how much was spent to the budget for each category
    totals = get_category_totals(expenses)
    categories = list(limits.keys())
    spent = []
    for c in categories:
        spent.append(totals.get(c, 0))
    budget = list(limits.values())

    x = range(len(categories))
    plt.bar([i - 0.2 for i in x], budget, width=0.4, label="Budget")
    plt.bar([i + 0.2 for i in x], spent, width=0.4, label="Spent")
    plt.xticks(list(x), categories)
    plt.ylabel("Dollars")
    plt.title("Budget vs. Spent")
    plt.legend()
    plt.show()


def show_spending_over_time(expenses): # Shows how much was spent on each day
    daily = {}
    for e in expenses:
        daily[e.date] = daily.get(e.date, 0) + e.amount
    if len(daily) == 0:
        print("No expenses to chart yet.")
        return
    dates = sorted(daily.keys())
    amounts = [daily[d] for d in dates]
    plt.plot(dates, amounts, marker="o")
    plt.xticks(rotation=45)
    plt.ylabel("Dollars")
    plt.title("Spending Over Time")
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    from coding.expense import Expense

    test = [
        Expense(12.50, "Food", "2026-11-13", "Chipotle"),
        Expense(60.00, "Fun", "2026-11-10", "Concert"),
        Expense(8.00, "Food", "2026-11-15", "Starbucks"),
        Expense(25.00, "Fun", "2026-11-15", "Movies"),
    ]
    limits = {"Food": 100, "Fun": 50}

    show_category_pie(test)
    show_budget_vs_spent(test, limits)
    show_spending_over_time(test)