class Expense:
    def __init__(self, amount, category, date, note):
        self.amount = amount
        self.category = category
        self.date = date
        self.note = note
    
    def __str__(self): #formats the amount with 2 decimal places, like $12.50.
        return f"{self.date} | {self.category} | ${self.amount:.2f} | {self.note}"

    
    def to_dict(self): 
        return {
            "amount": self.amount,
            "category": self.category,
            "date": self.date,
            "note": self.note
        }

    @staticmethod
    def from_dict(data): # gets dictionaries back, and this turns each one into a real Expense object
        return Expense(data["amount"], data["category"], data["date"], data["note"])

if __name__ == "__main__":
    e = Expense(12.50, "Food", "2026-11-13", "Chipotle")
    print(e)
    print(e.to_dict())
    copy = Expense.from_dict(e.to_dict())
    print(copy)