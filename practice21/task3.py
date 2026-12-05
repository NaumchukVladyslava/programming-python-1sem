print("Naumchuk Vladyslava, IT-31")

import csv
from pathlib import Path


class Expense:
    currency = "UAH"
    created = 0

    def __init__(self, date, category, amount, comment=""):
        self.date = date
        self.category = category
        self.amount = float(amount)
        self.comment = comment

        Expense.created += 1

    @classmethod
    def set_currency(cls, code):
        cls.currency = code

    def __str__(self):
        return (
            f"{self.date} | {self.category} | "
            f"{self.amount:.2f} {self.currency}"
        )


path = Path(__file__).parent / "data" / "expenses.csv"

expenses = []

with path.open(encoding="utf-8") as file:
    reader = csv.reader(file, delimiter=";")

    for row in reader:
        if not row or row[0].startswith("#"):
            continue

        if len(row) != 4:
            continue

        date, category, amount, comment = row

        expenses.append(
            Expense(date, category, amount, comment)
        )


print("\nExpenses in UAH:")

for expense in expenses:
    print(expense)

print("\nCreated objects:", Expense.created)

Expense.set_currency("USD")

print("\nExpenses in USD:")

for expense in expenses:
    print(expense)

print("\nCurrency:", Expense.currency)