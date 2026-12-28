# budget.py - the Budget class for BudgetBuddy.
# It stores a monthly spending limit for each category (Food, Fun, etc.)
# and figures out how much of each budget has been used.
# It only uses plain numbers, so it doesn't need the Expense class.
OK = 'ok' #under the warning percent
WARNING = "warning" # close to the limit (80% or more by default)
OVER = "over"       # spent more than the limit
NO_BUDGET = "no_budget"  # this category has no budget set

class Budget:
    # Runs when you create a new Budget, like: b = Budget()
    def __init__(self, warning_percent=80):
        self.limits = {} #holds the limits, like {"Food": 200.0}
        self.warning_percent = warning_percent # when to start warning (80%)
     
     #Save a limit for a category
    def set_budget(self,category,amount):
        if amount < 0:
            # A limit below $0 doesn't make sense, so stop and show an error
            raise ValueError("Budget amount cannot be negative")
            # Store it in the dictionary. float() turns 200 into 200.0
        self.limits[category] = float(amount)

    # Looks up a limit. Example: b.get_budget("Food") gives 200.0
    # .get() gives back None (meaning "nothing") if the category isn't there,
    # instead of crashing.
    def get_budget(self, category):
        return self.limits.get(category)

    # Deletes a limit. The None means "if it isn't there, do nothing
    # instead of crashing."
    def remove_budget(self, category):
        self.limits.pop(category,None)


        #-------------Calculation portion---------------#

    # PERCENT USED: spent / limit * 100
    # Example: spent 170, limit 200 -> 170 / 200 * 100 = 85.0
    def percent_used(self,category,spent):
        limit = self.get_budget(category)
        if limit is None:
            return None ## no limit was set, so there's no percent to give
        if limit == 0:
             # A $0 limit would make us divide by zero, which crashes Python.
            # So we choose the answer: 100% if you spent anything, 0% if not.
            if spent > 0:
                return 100.0
            else:
                return 0.0
        return (spent / limit) * 100

    # MONEY LEFT: limit - spent
    # Example: limit 200, spent 170 -> 30. If you overspend it's negative.
    def remaining(self, category, spent):
        limit = self.get_budget(category)
        if limit is None:
            return None  ## no limit, so nothing to subtract from
        return limit - spent
        
    # ----- PICKING THE LABEL -----

    # Python checks these in order and stops at the first one that's true,
    # so the order matters:
    #   1. no limit set?            -> no_budget
    #   2. spent more than limit?   -> over
    #   3. used 80% or more?        -> warning
    #   4. anything else            -> ok
    def status(self, category, spent):
        limit = self.get_budget(category)
        if limit is None:
            return NO_BUDGET
        if spent > limit:
            return OVER
        if self.percent_used(category, spent) >= self.warning_percent:
            return WARNING
        return OK

    # ----- CHECKING EVERYTHING AT ONCE -----

    # Takes ALL your spending and builds a full report.
    # totals is a dictionary like {"Food": 170, "Fun": 65}
    def check_all(self, totals):
        # STEP 1: Make a list of every category we need to check.
        # Start with the categories that have spending...
        categories = list(totals.keys())
        # ...then add categories that have a limit but no spending yet,
        # so they still show up in the report.
        for category in self.limits:
            if category not in categories:
                categories.append(category)

        results = {}
        for category in categories:
            spent = totals.get(category,0) # # if there's no spending, use 0
            ## Save everything we know about this category in one place
            results[category] = {
                "spent": spent,       # dollars spent
                "limit": self.get_budget(category), # the limit (or None)
                "percent": self.percent_used(category, spent),  # percent used
                "remaining": self.remaining(category, spent),   #money left
                "status": self.status(category,spent),       # ok / warning / over / no_budget
            }
            # This line is lined up with the "for", so it runs AFTER the loop
        # finishes and returns the whole report.
        return results
    
    # Builds the messages to show the user. Only categories that are
    # over budget or near the limit get a message.
    def warnings(self, totals):
        messages = []   ## an empty list to collect messages
        results = self.check_all(totals) # # get the full report first

        # sorted() puts the categories in A-to-Z order
        for category in sorted(results):
            info = results[category] #this category report
            status = info["status"]
            percent = info["percent"]
            remaining = info["remaining"]

            if status == OVER:
                over_by = abs(remaining) ## remaining is negative here, abs() makes it positive
                messages.append(f"{category}: over budget by ${over_by:.2f}!")
            elif status == WARNING:
                # :.0f means "no decimals" and :.2f means "2 decimals" (for money)
                messages.append(f"{category}: {percent:.0f}% of budget used (${remaining:.2f} left).")
                # "ok" and "no_budget" categories get no message

        return messages

        # ----- SAVING AND LOADING (for the JSON file) -----

     # Turns the Budget into a plain dictionary, which can be saved as JSON.
    def to_dict(self):
        return {"limits": self.limits, "warning_percent": self.warning_percent}


    # Does the opposite: turns saved data back into a Budget.
    # @classmethod means you call it on the class itself, because when
    # loading there is no Budget yet: Budget.from_dict(saved_data)
    # "cls" means "the Budget class", so cls(...) is the same as Budget(...)
    @classmethod
    def from_dict(cls, data):
        budget = cls(data.get("warning_percent", 80)) ## make a new Budget (use 80 if missing)
        for category, amount in data.get("limits", {}).items():
            budget.set_budget(category, amount)  # add each saved limit
        return budget

    # ----- PRINTING -----

    # Controls what you see when you print a Budget.
    # Without this you'd see something ugly like <Budget object at 0x...>
    def __repr__(self):
        return f"Budget({self.limits})"


# ---------- TEST AREA ----------
# This only runs when you run budget.py directly.
# It does NOT run when another file imports Budget.
if __name__ == "__main__":
    # Make a budget and set three limits
    b = Budget()
    b.set_budget("Food", 200)
    b.set_budget("Transport", 80)
    b.set_budget("Fun", 50)

    # Made-up spending for this month
    spending = {"Food": 170, "Transport":30, "Fun":65, "Misc": 20}

    # Print each warning message
    # Food is at 85% -> warning.  Fun is over by $15 -> over.
    # Transport is only ~38% -> no message.  Misc has no limit -> no message.
    for line in b.warnings(spending):
        print(line)

     # Misc has spending but no limit, so this prints: no_budget
    print(b.check_all(spending)["Misc"]["status"])
    # Save the budget to a dictionary, load it back, and print it
    # to prove saving and loading works
    print(Budget.from_dict(b.to_dict()))