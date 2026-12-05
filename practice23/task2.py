print("Naumchuk Vladyslava, IT-31")

import csv
from pathlib import Path

from exporters import CsvExporter, JsonExporter, TxtExporter, Expense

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


exporters = [
    CsvExporter(),
    JsonExporter(),
    TxtExporter()
]

for exporter in exporters:
    path = exporter.target("report")
    exporter.export(expenses, path)

    print(f"saved: {path} ({len(expenses)} records)")