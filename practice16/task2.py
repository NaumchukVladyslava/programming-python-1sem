print("Naumchuk Vladyslava, IT-31")

import json
from datetime import date
from pathlib import Path

src = Path("data/expenses.json")
dst = Path("data/expenses_updated.json")

with src.open(encoding="utf-8") as f:
    records = json.load(f)

new_record = {
    "date": date.today().isoformat(),
    "category": "food",
    "amount": 120.0,
    "comment": "test record",
}
records.append(new_record)
added = 1

before = len(records)
records = [r for r in records if r["amount"] >= 10]
removed = before - len(records)

with dst.open("w", encoding="utf-8") as f:
    json.dump(records, f, indent=2, ensure_ascii=False)

print(f"added: {added}, removed: {removed}")
print(f"saved: {dst} ({len(records)} records)")