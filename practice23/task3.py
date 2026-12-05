print("Naumchuk Vladyslava, IT-31")

import csv
from pathlib import Path

from exporters import Exporter, Expense


class IncompleteHtmlExporter(Exporter):
    def extension(self):
        return "html"

try:
    IncompleteHtmlExporter()
except TypeError as error:
    print("error:", error)

class HtmlExporter(Exporter):
    def extension(self):
        return "html"

    def export(self, expenses, path):
        rows = ""

        for expense in expenses:
            rows += (
                f"<tr>"
                f"<td>{expense.date}</td>"
                f"<td>{expense.category}</td>"
                f"<td>{expense.amount:.2f}</td>"
                f"<td>{expense.comment}</td>"
                f"</tr>"
            )

        html = f"""
        <!DOCTYPE html>
        <html lang="uk">
        <head>
            <meta charset="UTF-8">
            <title>Expense Report</title>
        </head>
        <body>
            <h1>Звіт витрат</h1>
            <table border="1">
                <tr>
                    <th>Дата</th>
                    <th>Категорія</th>
                    <th>Сума</th>
                    <th>Коментар</th>
                </tr>
                {rows}
            </table>
        </body>
        </html>
        """

        Path(path).write_text(html, encoding="utf-8")
        return Path(path)


data_path = Path(__file__).parent / "data" / "expenses.csv"

expenses = []

with data_path.open(encoding="utf-8") as file:
    reader = csv.reader(file, delimiter=";")

    for row in reader:
        if not row or row[0].startswith("#"):
            continue

        if len(row) != 4:
            continue

        expenses.append(
            Expense(row[0], row[1], row[2], row[3])
        )

exporter = HtmlExporter()
path = exporter.target("report")
exporter.export(expenses, path)

print("saved:", path)