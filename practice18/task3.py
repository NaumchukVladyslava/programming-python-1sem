print("Naumchuk Vladyslava, IT-31")

import csv
from pathlib import Path


class Expense:
    def __init__(self, date, category, amount, comment):
        self.date = date
        self.category = category
        self.amount = float(amount)
        self.comment = comment

    def is_big(self, limit):
        return self.amount > limit

    def describe(self):
        return (
            f"{self.date} {self.category} "
            f"{self.amount:.2f} ({self.comment})"
        )


def load_expenses():
    path = Path(__file__).parent / "data" / "expenses.csv"
    expenses = []

    with path.open(encoding="utf-8") as file:
        reader = csv.reader(file, delimiter=";")

        for row in reader:
            if not row:
                continue

            if row[0].startswith("#"):
                row[0] = row[0].lstrip("# ").strip()

                if row[0] == "date":
                    continue

            if len(row) != 4:
                continue

            date, category, amount, comment = row

            expenses.append(
                Expense(date, category, amount, comment)
            )

    return expenses


# expenses = load_expenses()
#
# print("records:", len(expenses))
#
# limit = 1000
#
# print(f"Big expenses (over {limit} UAH):")
#
# for expense in expenses:
#     if expense.is_big(limit):
#         print(expense.describe())

if __name__ == "__main__":
    expenses = load_expenses()

    print("records:", len(expenses))

    limit = 1000

    print(f"Big expenses (over {limit} UAH):")

    for expense in expenses:
        if expense.is_big(limit):
            print(expense.describe())