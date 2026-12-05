print("Naumchuk Vladyslava, IT-31")

import csv
from pathlib import Path
from datetime import datetime
import math


class Expense:
    def __init__(self, date, category, amount, comment=""):
        self.date = date
        self.category = category
        self.amount = float(amount)
        self.comment = comment

    @staticmethod
    def is_valid_date(text):
        try:
            datetime.strptime(text, "%Y-%m-%d")
            return True
        except ValueError:
            return False

    @staticmethod
    def is_valid_amount(value):
        try:
            amount = float(value)
            return math.isfinite(amount) and amount > 0
        except (ValueError, TypeError):
            return False

    @classmethod
    def from_csv_line(cls, line):
        try:
            date, category, amount, comment = line.strip().split(";")

            if not cls.is_valid_date(date):
                print("Skipped invalid date:", date)
                return None

            if not cls.is_valid_amount(amount):
                print("Skipped invalid amount:", amount)
                return None

            return cls(date, category, float(amount), comment)

        except ValueError:
            print("Skipped invalid row:", line.strip())
            return None


path = Path(__file__).parent / "data" / "expenses.csv"

expenses = []

with path.open(encoding="utf-8") as file:
    reader = csv.reader(file, delimiter=";")

    for row in reader:
        if not row or row[0].startswith("#"):
            continue

        if len(row) != 4:
            print("Skipped invalid row:", row)
            continue

        expense = Expense.from_csv_line(";".join(row))

        if expense is not None:
            expenses.append(expense)


print("\nValid records:", len(expenses))

print("\nValidation tests:")
print(Expense.is_valid_date("2026-02-28"))
print(Expense.is_valid_date("2026-02-30"))

print(Expense.is_valid_amount("85.5"))
print(Expense.is_valid_amount("-3"))
print(Expense.is_valid_amount("abc"))