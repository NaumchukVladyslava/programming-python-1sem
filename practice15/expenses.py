def parse_line(line):
    parts = line.strip().split(";")
    if len(parts) != 4:
        raise ValueError(f"expected 4 fields, got {len(parts)}: {line!r}")
    date, category, amount, comment = (p.strip() for p in parts)
    try:
        amount = float(amount)
    except ValueError:
        raise ValueError(f"amount is not a number: {amount!r}")
    return {"date": date, "category": category, "amount": amount, "comment": comment}


def total_by_category(records):
    totals = {}
    for r in records:
        totals[r["category"]] = totals.get(r["category"], 0.0) + r["amount"]
    return {cat: round(total, 2) for cat, total in totals.items()}


def load_expenses(path):
    records = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            try:
                records.append(parse_line(line))
            except ValueError:
                continue
    return records