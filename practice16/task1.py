print("Naumchuk Vladyslava, IT-31")

import json
from pathlib import Path

csv_path = Path("data/expenses.csv")
json_path = Path("data/expenses.json")

records = []
with csv_path.open(encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split(";")
        if len(parts) != 4:
            continue
        try:
            amount = float(parts[2])
        except ValueError:
            continue
        records.append({
            "date": parts[0].strip(),
            "category": parts[1].strip(),
            "amount": amount,
            "comment": parts[3].strip(),
        })

with json_path.open("w", encoding="utf-8") as f:
    json.dump(records, f, indent=2, ensure_ascii=False)

print(f"records: {len(records)}")
print(f"saved: {json_path} ({json_path.stat().st_size} bytes)")