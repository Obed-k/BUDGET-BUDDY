import json
import os
from coding.expense import Expense
from coding.budget import Budget
from coding.user import User

# Finds the data_files folder no matter where the program is run from
BASE_FOLDER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_FOLDER = os.path.join(BASE_FOLDER, "data_files")

EXPENSES_FILE = os.path.join(DATA_FOLDER, "expenses.json")
BUDGETS_FILE = os.path.join(DATA_FOLDER, "budgets.json")
USERS_FILE = os.path.join(DATA_FOLDER, "users.json")


def read_json(path, default): # Reads a JSON file. If it's missing or empty, returns the default instead of crashing
    try:
        with open(path, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return default



def write_json(path, data): # Writes data to a JSON file, neatly spaced so people can read it
    with open(path, "w") as f:
        json.dump(data, f, indent=4)


def load_expenses(): # Loads all expenses and turns each one back into an Expense object
    data = read_json(EXPENSES_FILE, [])
    expenses = []
    for item in data:
        expenses.append(Expense.from_dict(item))
    return expenses



def save_expenses(expenses): # Turns each Expense into a dictionary and saves the list
    data = []
    for e in expenses:
        data.append(e.to_dict())
    write_json(EXPENSES_FILE, data)


def load_budget(): # Loads the saved budget, or a new empty one if nothing is saved
    data = read_json(BUDGETS_FILE, {})
    return Budget.from_dict(data)



def save_budget(budget): # Saves the budget's limits and warning percent
    write_json(BUDGETS_FILE, budget.to_dict())


def load_users(): # Loads all users into a dictionary like {"akhil": User, "obed": User}
    data = read_json(USERS_FILE, {})
    users = {}
    for username, info in data.items():
        users[username] = User.from_dict(info)
    return users



def save_users(users): # Saves every user (only the hashed passwords, never the real ones)
    data = {}
    for username, user in users.items():
        data[username] = user.to_dict()
    write_json(USERS_FILE, data)



if __name__ == "__main__":
    # Save some test data
    save_expenses([
        Expense(12.50, "Food", "2026-11-13", "Chipotle"),
        Expense(60.00, "Fun", "2026-11-10", "Concert"),
    ])
    b = Budget()
    b.set_budget("Food", 100)
    save_budget(b)

    # Load it back to prove it saved
    for e in load_expenses():
        print(e)
    print(load_budget())

    # Put the files back to empty so test data doesn't get committed
    save_expenses([])
    save_budget(Budget())
    print("Test done, files reset.")