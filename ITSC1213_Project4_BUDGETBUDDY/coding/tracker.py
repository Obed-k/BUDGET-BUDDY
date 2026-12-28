def get_category_totals(expenses): # Adds up how much was spent in each category
    totals = {}
    for e in expenses:
        if e.category in totals:
            totals[e.category] += e.amount
        else:
            totals[e.category] = e.amount
    return totals


def get_total_spent(expenses): # Adds up every expense
    total = 0
    for e in expenses:
        total += e.amount
    return total



def get_average(expenses): # Finds the average cost of an expense
    if len(expenses) == 0:
        return 0
    return get_total_spent(expenses) / len(expenses)


def sort_by_amount(expenses): # Puts the biggest expenses first
    return sorted(expenses, key=lambda e: e.amount, reverse=True)



def sort_by_date(expenses): # Puts the newest expenses first
    return sorted(expenses, key=lambda e: e.date, reverse=True)



def filter_by_category(expenses, category): # Keeps only the expenses in one category
    result = []
    for e in expenses:
        if e.category == category:
            result.append(e)
    return result



def filter_by_month(expenses, month): # Keeps only the expenses from one month, like "2026-11"
    result = []
    for e in expenses:
        if e.date.startswith(month):
            result.append(e)
    return result



def get_biggest_expense(expenses): # Finds the single most expensive purchase
    if len(expenses) == 0:
        return None
    biggest = expenses[0]
    for e in expenses:
        if e.amount > biggest.amount:
            biggest = e
    return biggest

if __name__ == "__main__": #testing the code
    from coding.expense import Expense

    test = [
        Expense(12.50, "Food", "2026-11-13", "Chipotle"),
        Expense(60.00, "Fun", "2026-11-10", "Concert"),
        Expense(8.00, "Food", "2026-10-30", "Starbucks"),
    ]

    print("Totals:", get_category_totals(test))
    print("Total spent:", get_total_spent(test))
    print("Average:", round(get_average(test), 2))
    print("Biggest:", get_biggest_expense(test))
    print("Only Food:")
    for e in filter_by_category(test, "Food"):
        print("  ", e)
    print("Only November:")
    for e in filter_by_month(test, "2026-11"):
        print("  ", e)

