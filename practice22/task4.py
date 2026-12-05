print("Naumchuk Vladyslava, IT-31")

import csv
from pathlib import Path

class Money:
    def __init__(self, amount, currency="UAH"):
        self.cents = round(amount * 100)
        self.currency = currency


class Expense:
    def __init__(self, date, category, amount, comment):
        self.date = date
        self.category = category
        self.amount = Money(float(amount))


class ExpenseBook:
    def __init__(self, expenses=None):
        self.expenses = expenses if expenses is not None else []

    def total(self):
        return sum(
            expense.amount.cents
            for expense in self.expenses
        )

    def __gt__(self, budget):
        if not isinstance(budget, Money):
            return NotImplemented

        return self.total() > budget.cents


path = Path(__file__).parent / "data" / "expenses.csv"

expenses = []

with path.open(encoding="utf-8") as file:
    reader = csv.reader(file, delimiter=";")

    for row in reader:
        if not row or row[0].startswith("#"):
            continue

        if len(row) != 4:
            continue

        expenses.append(
            Expense(row[0], row[1], row[2], row[3])
        )


book = ExpenseBook(expenses)

budget_amount = float(input("Enter your monthly budget: "))
budget = Money(budget_amount)

total = book.total() / 100

print(f"\nTotal expenses: {total:.2f} UAH")
print(f"Monthly budget: {budget_amount:.2f} UAH")

if book > budget:
    print("Expenses are greater than the budget.")
else:
    print("Expenses fit within the budget.")