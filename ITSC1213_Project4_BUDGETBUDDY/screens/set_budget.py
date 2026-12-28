from coding.budget_menu import ask_category, ask_amount


def show_limits(budget): # Prints every budget limit that's been set
    if len(budget.limits) == 0:
        print("No budgets set yet.")
        return
    print("\nYour monthly budgets:")
    for category in sorted(budget.limits):
        print(f"  {category:<15}${budget.limits[category]:.2f}")
    print(f"Warnings start at {budget.warning_percent:g}% used.")


def run(budget): # The Set Budget screen
    while True:
        print("\n--- Set Budget ---")
        print("1. Set or change a limit")
        print("2. Remove a limit")
        print("3. Show my limits")
        print(f"4. Change warning percent (now {budget.warning_percent:g}%)")
        print("5. Back to home")
        choice = input("Choose 1-5: ").strip()

        if choice == "1":
            category = ask_category()
            amount = ask_amount(f"Monthly limit for {category}: $")
            budget.set_budget(category, amount)
            print(f"Saved: {category} limit is ${amount:.2f}")

        elif choice == "2":
            category = ask_category()
            if budget.get_budget(category) is None:
                print(f"{category} doesn't have a limit.")
            else:
                budget.remove_budget(category)
                print(f"Removed the limit for {category}.")

        elif choice == "3":
            show_limits(budget)

        elif choice == "4":
            percent = ask_amount("Warn me when this percent is used (0-100): ")
            if percent > 100:
                print("Please use a number from 0 to 100.")
            else:
                budget.warning_percent = percent
                print(f"Warnings now start at {percent:g}%.")

        elif choice == "5":
            return

        else:
            print("Please choose a number from 1 to 5.")