print("Naumchuk Vladyslava, IT-31")

import json
import sys
from pathlib import Path

settings_path = Path("settings.json")
expenses_path = Path("data/expenses.json")

default = {
    "owner": "Naumchuk Vladyslava",
    "group": "IT-31",
    "currency": "UAH",
    "monthly_limit": 15000,
    "categories": ["food", "transport", "coffee", "sweets", "household", "shopping", "rent"],
}

if not settings_path.exists():
    with settings_path.open("w", encoding="utf-8") as f:
        json.dump(default, f, indent=2, ensure_ascii=False)
    print("settings.json not found, default created")
    sys.exit(0)

try:
    with settings_path.open(encoding="utf-8") as f:
        settings = json.load(f)
except json.JSONDecodeError as e:
    print(f"error: settings.json is broken, line {e.lineno}, column {e.colno}: {e.msg}",
          file=sys.stderr)
    sys.exit(1)

with expenses_path.open(encoding="utf-8") as f:
    records = json.load(f)

spent = sum(r["amount"] for r in records)
limit = settings["monthly_limit"]
currency = settings["currency"]
print(f"limit: {limit:.2f} {currency}, spent: {spent:.2f} {currency}, left: {limit - spent:.2f} {currency}")
if spent > limit:
    print("limit exceeded!")