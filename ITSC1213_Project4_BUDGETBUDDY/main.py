from getpass import getpass
from coding import storage
from coding.user import sign_up, log_in
from screens import add_expense, view_expenses, set_budget, summary, view_charts


def login_screen(): # Lets the user sign up or log in before using the app
    users = storage.load_users()

    while True:
        print("\n===== Welcome to BudgetBuddy =====")
        print("1. Log in")
        print("2. Sign up")
        print("3. Quit")
        choice = input("Choose 1-3: ").strip()

        if choice == "1":
            username = input("Username: ").strip()
            password = getpass("Password: ")
            user = log_in(users, username, password)
            if user:
                print(f"Welcome back, {user.username}!")
                return user
            print("Wrong username or password.")

        elif choice == "2":
            username = input("Pick a username: ").strip()
            password = getpass("Pick a password (6+ characters): ")
            error = sign_up(users, username, password)
            if error:
                print(error)
            else:
                storage.save_users(users)
                print("Account created! You can log in now.")

        elif choice == "3":
            return None

        else:
            print("Please choose 1, 2, or 3.")


def main(): # The home screen that opens every other screen
    user = login_screen()
    if user is None:
        print("Goodbye!")
        return

    expenses = storage.load_expenses()
    budget = storage.load_budget()

    while True:
        print(f"\n===== BudgetBuddy ({user.username}) =====")
        print("1. Add an expense")
        print("2. View expenses")
        print("3. Set a budget")
        print("4. Monthly summary")
        print("5. View charts")
        print("6. Log out")
        choice = input("Choose 1-6: ").strip()

        if choice == "1":
            add_expense.run(expenses)
        elif choice == "2":
            view_expenses.run(expenses)
        elif choice == "3":
            set_budget.run(budget)
        elif choice == "4":
            summary.run(expenses, budget)
        elif choice == "5":
            view_charts.run(expenses, budget)
        elif choice == "6":
            print("Logged out. Goodbye!")
            break
        else:
            print("Please choose a number from 1 to 6.")

        # Save after every screen so nothing gets lost
        storage.save_expenses(expenses)
        storage.save_budget(budget)


if __name__ == "__main__":
    main()