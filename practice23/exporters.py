from abc import ABC, abstractmethod
from pathlib import Path
import csv
import json

class Exporter(ABC):

    @abstractmethod
    def export(self, expenses, path):
        """Save expenses to a file."""

    def target(self, name):
        return Path(f"{name}.{self.extension()}")

    @abstractmethod
    def extension(self):
        """Return file extension."""

class Expense:
    def __init__(self, date, category, amount, comment=""):
        self.date = date
        self.category = category
        self.amount = float(amount)
        self.comment = comment

class CsvExporter(Exporter):
    def extension(self):
        return "csv"

    def export(self, expenses, path):
        with Path(path).open(
            "w", newline="", encoding="utf-8"
        ) as file:
            writer = csv.writer(file, delimiter=";")
            writer.writerow(["date", "category", "amount", "comment"])

            for expense in expenses:
                writer.writerow([
                    expense.date,
                    expense.category,
                    expense.amount,
                    expense.comment
                ])

        return Path(path)

class JsonExporter(Exporter):
    def extension(self):
        return "json"

    def export(self, expenses, path):
        data = [
            {
                "date": expense.date,
                "category": expense.category,
                "amount": expense.amount,
                "comment": expense.comment
            }
            for expense in expenses
        ]

        Path(path).write_text(
            json.dumps(data, indent=2, ensure_ascii=False),
            encoding="utf-8"
        )

        return Path(path)

class TxtExporter(Exporter):
    def extension(self):
        return "txt"

    def export(self, expenses, path):
        lines = []

        for expense in expenses:
            lines.append(
                f"{expense.date} | {expense.category} | "
                f"{expense.amount:.2f} UAH | {expense.comment}"
            )

        total = sum(expense.amount for expense in expenses)
        lines.append(f"\nTotal: {total:.2f} UAH")

        Path(path).write_text(
            "\n".join(lines),
            encoding="utf-8"
        )

        return Path(path)

if __name__ == "__main__":
    print("Naumchuk Vladyslava, IT-31")

    try:
        Exporter()
    except TypeError as error:
        print("error:", error)