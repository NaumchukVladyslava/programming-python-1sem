print("Naumchuk Vladyslava, IT-31")

import math
import sys
from pathlib import Path
from datetime import date, timedelta

csv_file = Path(__file__).parent / "data" / "expenses.csv"

weekdays = [
    "Monday", "Tuesday", "Wednesday", "Thursday",
    "Friday", "Saturday", "Sunday"
]

def main():
    if not csv_file.exists():
        print(f"error: file not found: {csv_file}", file=sys.stderr)
        sys.exit(1)

    records = []

    with csv_file.open("r", encoding="utf-8-sig") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.strip()

            if not line or line.startswith("#"):
                continue

            parts = line.split(";")
            if len(parts) < 3:
                print(f"warning: invalid line {line_number}: skipped", file=sys.stderr)
                continue

            try:
                expense_date = date.fromisoformat(parts[0].strip())
                amount = float(parts[2].strip().replace(",", "."))
                if amount < 0:
                    raise ValueError
            except ValueError:
                # Дозволяємо пропустити заголовок таблиці
                if line_number == 1 and parts[0].strip().lower() in ("date", "дата"):
                    continue
                print(f"warning: invalid line {line_number}: skipped", file=sys.stderr)
                continue

            records.append((expense_date, amount))

    if not records:
        print("Немає коректних записів про витрати.", file=sys.stderr)
        sys.exit(1)

    records.sort(key=lambda item: item[0])
    first_date = records[0][0]
    last_date = records[-1][0]
    period_days = (last_date - first_date).days + 1

    daily_totals = {}
    for expense_date, amount in records:
        daily_totals[expense_date] = daily_totals.get(expense_date, 0.0) + amount

    all_days = [
        first_date + timedelta(days=offset)
        for offset in range(period_days)
    ]
    daily_values = [daily_totals.get(day, 0.0) for day in all_days]

    print(
        f"period: {first_date:%d.%m.%Y} ({first_date:%A}) - "
        f"{last_date:%d.%m.%Y} ({last_date:%A}), {period_days} days"
    )

    weekday_totals = [0.0] * 7
    for day, amount in daily_totals.items():
        weekday_totals[day.weekday()] += amount

    print("\nweekday      total")
    for index, weekday in enumerate(weekdays):
        print(f"{weekday:<12} {weekday_totals[index]:.2f}")

    total = math.fsum(daily_values)
    average = total / period_days
    variance = math.fsum((value - average) ** 2 for value in daily_values) / period_days
    standard_deviation = math.sqrt(variance)

    top_day = max(all_days, key=lambda day: daily_totals.get(day, 0.0))
    top_amount = daily_totals.get(top_day, 0.0)
    no_spend_days = sum(1 for value in daily_values if value == 0)

    month_start = last_date.replace(day=1)
    if last_date.month == 12:
        next_month_start = date(last_date.year + 1, 1, 1)
    else:
        next_month_start = date(last_date.year, last_date.month + 1, 1)

    days_in_month = (next_month_start - month_start).days
    days_left = (next_month_start - last_date).days - 1
    month_forecast = average * days_in_month

    print(f"\ntotal:        {total:.2f}")
    print(f"per day:      {average:.2f} +- {standard_deviation:.2f}")
    print(f"top day:      {top_day:%d.%m.%Y} ({top_day:%A}), {top_amount:.2f}")
    print(f"no-spend days: {no_spend_days}")
    print(f"days in {last_date:%B}: {days_in_month}, left after {last_date:%d.%m}: {days_left}")
    print(f"month forecast: {month_forecast:.2f}")

    # Додаткова перевірка переходу року та високосного року
    dec_test = date(2026, 12, 15)
    feb_test = date(2028, 2, 10)
    print("\nmonth-length checks:")
    print(f"December 2026: {(date(2027, 1, 1) - date(2026, 12, 1)).days}")
    print(f"February 2028: {(date(2028, 3, 1) - date(2028, 2, 1)).days}")


if __name__ == "__main__":
    main()