print("Naumchuk Vladyslava, IT-31")

import csv
import json
from pathlib import Path


class Expense:
    def __init__(self, date, category, amount, comment=""):
        self.date = date
        self.category = category
        self.amount = float(amount)
        self.comment = comment

    @classmethod
    def from_csv_line(cls, line):
        date, category, amount, comment = line.strip().split(";")
        return cls(date, category, float(amount), comment)

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["date"],
            data["category"],
            data["amount"],
            data.get("comment", "")
        )

    @classmethod
    def from_input(cls):
        date = input("Date: ")
        category = input("Category: ")
        amount = float(input("Amount: "))
        comment = input("Comment: ")

        return cls(date, category, amount, comment)

    def to_dict(self):
        return {
            "date": self.date,
            "category": self.category,
            "amount": self.amount,
            "comment": self.comment
        }


base_path = Path(__file__).parent / "data"

csv_expenses = []

with (base_path / "expenses.csv").open(encoding="utf-8") as file:
    reader = csv.reader(file, delimiter=";")

    for row in reader:
        if not row or row[0].startswith("#"):
            continue

        if len(row) != 4:
            continue

        line = ";".join(row)
        csv_expenses.append(Expense.from_csv_line(line))


with (base_path / "expenses.json").open(encoding="utf-8") as file:
    json_data = json.load(file)

json_expenses = [
    Expense.from_dict(item) for item in json_data
]

print("CSV records:", len(csv_expenses))
print("JSON records:", len(json_expenses))

print(
    "Same data:",
    [e.to_dict() for e in csv_expenses]
    == [e.to_dict() for e in json_expenses]
)

print("\nExample from CSV:")
print(csv_expenses[0].category, csv_expenses[0].amount)

print("\nCreate expense from input:")
new_expense = Expense.from_input()
print(new_expense.to_dict())