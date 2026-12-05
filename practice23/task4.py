print("Naumchuk Vladyslava, IT-31")

import csv
import sys
from pathlib import Path

from exporters import (
    Expense,
    CsvExporter,
    JsonExporter,
    TxtExporter
)

def main():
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

    exporters = {
        "csv": CsvExporter(),
        "json": JsonExporter(),
        "txt": TxtExporter()
    }

    if len(sys.argv) != 2:
        print("Usage: python3 task4.py [csv|json|txt]")
        return 2

    format_name = sys.argv[1].lower()

    if format_name not in exporters:
        print(
            "Unknown format. Available formats:",
            ", ".join(exporters)
        )
        return 2

    exporter = exporters[format_name]
    path = exporter.target("report")

    exporter.export(expenses, path)

    print(f"saved: {path} ({len(expenses)} records)")

    return 0

if __name__ == "__main__":
    sys.exit(main())