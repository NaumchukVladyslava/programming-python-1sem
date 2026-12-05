print("Naumchuk Vladyslava, IT-31")

import csv
from pathlib import Path

class Expense:
    def __init__(self, date, category, amount, comment):
        self.date = date
        self.category = category
        self.amount = float(amount)
        self.comment = comment

    def __str__(self):
        return f"{self.date} | {self.category} | {self.amount:.2f} UAH"


class ExpenseBook:
    def __init__(self, expenses=None):
        self.expenses = expenses if expenses is not None else []

    def __len__(self):
        return len(self.expenses)

    def __contains__(self, category):
        return any(
            expense.category == category
            for expense in self.expenses
        )

    def __iter__(self):
        return iter(self.expenses)

    def __getitem__(self, index):
        return self.expenses[index]

    def __add__(self, other):
        if not isinstance(other, ExpenseBook):
            return NotImplemented

        return ExpenseBook(self.expenses + other.expenses)

    def __str__(self):
        total = sum(expense.amount for expense in self.expenses)

        return (
            f"Кількість витрат: {len(self)}\n"
            f"Загальна сума: {total:.2f} UAH"
        )


path = Path(__file__).parent / "data" / "expenses.csv"

first_half = []
second_half = []

with path.open(encoding="utf-8") as file:
    reader = csv.reader(file, delimiter=";")

    for row in reader:
        if not row or row[0].startswith("#"):
            continue

        if len(row) != 4:
            continue

        expense = Expense(
            row[0],
            row[1],
            row[2],
            row[3]
        )

        day = int(row[0].split("-")[2])

        if day <= 15:
            first_half.append(expense)
        else:
            second_half.append(expense)


book1 = ExpenseBook(first_half)
book2 = ExpenseBook(second_half)

print("\nFirst half:")
print(book1)

print("\nSecond half:")
print(book2)

print("\nCombined book:")
combined = book1 + book2
print(combined)

print("\nNumber of expenses:", len(combined))

print("Is food category present:", "food" in combined)

print("\nFirst expense:")
print(combined[0])

print("\nAll expenses:")

for expense in combined:
    print(expense)