# budget_menu.py
# A terminal menu where the user creates their own budget limits,
# adds spending, and sees a report with warnings.
# It uses the Budget class from budget.py, so both files must be in the same folder.

import math                  # used to reject "nan" and "inf" when the user types an amount
from coding.budget import Budget    # the Budget class that stores limits and checks spending


# ---------- INPUT HELPERS ----------
# These two functions ask the user a question and keep asking until the
# answer is valid. The menu functions below use them so they never get bad data.

# Asks for a category name and returns it cleaned up.
# .strip() removes extra spaces and .title() capitalizes it, so "  food " and
# "FOOD" both become "Food" and count as the same category.
def ask_category():
    while True:                  # loop until we return a good answer
        name = input("Category (like Food or Fun): ").strip().title()
        if name:                 # an empty name is False, so only real names pass
            return name
        print("Please type a name.")


# Asks for a dollar amount and returns it as a number.
# prompt is the question to show, like "Monthly limit for Food: $"
def ask_amount(prompt):
    while True:
        try:
            # Remove a "$" if the user typed one, then turn the text into a number.
            # float() crashes with ValueError on text like "abc", so we catch that.
            amount = float(input(prompt).replace("$", ""))
        except ValueError:
            print("Please type a number, like 200 or 49.99")
            continue             # go back to the top and ask again
        # Reject negatives, and also "nan" and "inf", which float() accepts
        # but are not real amounts of money.
        if not math.isfinite(amount) or amount < 0:
            print("Please type a number that is 0 or higher.")
            continue
        return amount


# ---------- THE REPORT ----------
# Prints one line for each category, then any warning messages.
# budget holds the limits. spending is a dictionary like {"Food": 170}.
def show_report(budget, spending):
    # check_all gives one report per category: spent, limit, percent, status.
    # It includes categories that have spending, a limit, or both.
    results = budget.check_all(spending)
    if not results:              # nothing to show yet, so stop early
        print("\nNothing to show yet. Add a budget or some spending first.")
        return

    print()                      # blank line before the report
    for category in sorted(results):     # A-to-Z order
        info = results[category]
        # A category with spending but no limit has no percent either,
        # so show "no limit" and "-" instead of a number.
        if info["limit"] is None:
            limit = "no limit"
            percent = "-"
        else:
            limit = f"${info['limit']:.2f}"          # 2 decimals, like $200.00
            percent = f"{info['percent']:.0f}%"      # no decimals, like 85%
        # {category:<15} pads the name to 15 characters so the columns line up
        print(f"{category:<15} spent ${info['spent']:.2f} | limit {limit} | {percent} | {info['status']}")

    # Only categories that are near the limit or over it get a message
    messages = budget.warnings(spending)
    if messages:
        print("\nWarnings:")
        for message in messages:
            print("  " + message)


# ---------- MENU OPTIONS ----------
# Each menu choice has its own function, so main() stays short.

# Menu option 1: the user creates (or changes) a limit for a category
def set_limit(budget):
    category = ask_category()
    amount = ask_amount(f"Monthly limit for {category}: $")
    budget.set_budget(category, amount)      # saves it in the Budget object
    print(f"Saved: {category} limit is ${amount:.2f}")


# Menu option 2: the user deletes a limit
def remove_limit(budget):
    category = ask_category()
    # If there is no limit, say so and leave the function early
    if category not in budget.limits:
        print(f"{category} doesn't have a limit.")
        return
    budget.remove_budget(category)
    print(f"Removed the limit for {category}.")


# Menu option 3: the user adds spending
# spending is a dictionary like {"Food": 170}. Adding to a category that
# already has spending increases the total instead of replacing it.
def add_spending(spending):
    category = ask_category()
    amount = ask_amount(f"Amount spent on {category}: $")
    # .get(category, 0) gives the current total, or 0 if this is the first spending
    spending[category] = spending.get(category, 0) + amount
    print(f"Added ${amount:.2f} to {category}.")


# Menu option 5: the user chooses when warnings start (default is 80%)
def change_percent(budget):
    percent = ask_amount("Warn me when this percent is used (0-100): ")
    # ask_amount already blocks negatives, so only the upper limit is checked here
    if percent > 100:
        print("Please use a number from 0 to 100.")
        return
    budget.warning_percent = percent
    print(f"Warnings now start at {percent:g}%.")    # :g drops a useless ".0"


# ---------- THE MAIN MENU ----------
def main():
    budget = Budget()    # this user's own budget, starts empty
    spending = {}        # stand-in for expenses until the Expense class is ready

    while True:          # show the menu again and again until the user quits
        # The warning percent in option 5 updates each time the menu shows
        print(f"""
===== BudgetBuddy =====
1. Set a budget limit
2. Remove a budget limit
3. Add spending
4. Show report and warnings
5. Change warning percent (now {budget.warning_percent:g}%)
6. Quit""")
        choice = input("Choose 1-6: ").strip()

        # Each choice calls one function from above
        if choice == "1":
            set_limit(budget)
        elif choice == "2":
            remove_limit(budget)
        elif choice == "3":
            add_spending(spending)
        elif choice == "4":
            show_report(budget, spending)
        elif choice == "5":
            change_percent(budget)
        elif choice == "6":
            print("Goodbye!")
            break        # leaves the while loop, which ends the program
        else:
            print("Please choose a number from 1 to 6.")


# Runs main() only when this file is run directly, not when it is imported
if __name__ == "__main__":
    main()