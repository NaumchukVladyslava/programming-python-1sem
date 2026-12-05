print("Naumchuk Vladyslava, IT-31")

import csv
from pathlib import Path


class Expense:
    def __init__(self, amount):
        self.amount = float(amount)

    def balance_change(self):
        return -self.amount


class Income:
    def __init__(self, category, amount):
        self.category = category
        self.amount = float(amount)

    def balance_change(self):
        return self.amount


class Transfer:
    def __init__(self, amount):
        self.amount = float(amount)

    def balance_change(self):
        return 0


# Завантаження витрат із CSV
path = Path(__file__).parent / "data" / "expenses.csv"

expenses = []

with path.open(encoding="utf-8") as file:
    reader = csv.reader(file, delimiter=";")

    for row in reader:
        if not row or row[0].startswith("#"):
            continue

        if len(row) != 4:
            continue

        expenses.append(Expense(row[2]))


# Доходи
stipend = float(input("Enter scholarship: "))
part_time = float(input("Enter part-time income: "))

incomes = [
    Income("scholarship", stipend),
    Income("part-time", part_time)
]

# Переказ між власними картками
transfer = Transfer(500)

# Загальний список різних об'єктів
operations = incomes + expenses + [transfer]

# Розрахунки
income_total = sum(item.amount for item in incomes)

expense_total = sum(item.amount for item in expenses)

transfer_total = sum(
    item.balance_change() for item in [transfer]
)

balance = sum(
    operation.balance_change()
    for operation in operations
)

print("\nincome:   ", f"{income_total:.2f}")
print("expenses: ", f"{-expense_total:.2f}")
print("transfers:", f"{transfer_total:.2f}")
print("balance:  ", f"{balance:.2f}")