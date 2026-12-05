print("Naumchuk Vladyslava, IT-31")

from pathlib import Path
from tabulate import tabulate

path = Path(__file__).parent / "data" / "expenses.csv"

totals = {}
with path.open(encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split(";")
        try:
            category = parts[1].strip()
            amount = float(parts[2])
        except (IndexError, ValueError):
            continue
        row = totals.setdefault(category, [0, 0.0])
        row[0] += 1
        row[1] += amount

rows = [[cat, count, total] for cat, (count, total) in totals.items()]
rows.append(["TOTAL",
             sum(r[1] for r in rows),
             sum(r[2] for r in rows)])

print(tabulate(rows, headers=["category", "count", "total"],
               tablefmt="github", floatfmt=".2f"))