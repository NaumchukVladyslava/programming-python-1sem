print("Naumchuk Vladyslava, IT-31")

from task3 import Expense, load_expenses


class ExpenseBook:
    def __init__(self):
        self.expenses = []

    def add(self, expense):
        self.expenses.append(expense)

    def total(self):
        return sum(expense.amount for expense in self.expenses)

    def by_category(self, category):
        return sum(
            expense.amount
            for expense in self.expenses
            if expense.category == category
        )

    def top(self, n):
        return sorted(
            self.expenses,
            key=lambda expense: expense.amount,
            reverse=True
        )[:n]


expenses = load_expenses()

book = ExpenseBook()

for expense in expenses:
    book.add(expense)

print("Records:", len(book.expenses))
print(f"Total: {book.total():.2f} UAH")

print("\nExpenses by category:")

categories = sorted(set(
    expense.category for expense in book.expenses
))

for category in categories:
    print(f"{category}: {book.by_category(category):.2f} UAH")

print("\nTop 3 expenses:")

for expense in book.top(3):
    print(expense.describe())