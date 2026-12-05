print("Naumchuk Vladyslava, IT-31")

import csv
from pathlib import Path

class Money:
    def __init__(self, amount, currency="UAH"):
        self.cents = round(amount * 100)
        self.currency = currency

    @classmethod
    def from_cents(cls, cents, currency="UAH"):
        money = cls(0, currency)
        money.cents = cents
        return money

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        if self.currency != other.currency:
            raise ValueError("Different currencies")

        return Money.from_cents(
            self.cents + other.cents,
            self.currency
        )

    def __lt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        if self.currency != other.currency:
            raise ValueError("Different currencies")

        return self.cents < other.cents

    def __str__(self):
        return f"{self.cents / 100:.2f} {self.currency}"

    def __repr__(self):
        return f"Money({self.cents / 100:.2f}, {self.currency!r})"


path = Path(__file__).parent / "data" / "expenses.csv"

items = []

with path.open(encoding="utf-8") as file:
    reader = csv.reader(file, delimiter=";")

    for row in reader:
        if not row or row[0].startswith("#"):
            continue

        if len(row) != 4:
            continue

        items.append(Money(float(row[2])))


print("\nSorted expenses:")

for item in sorted(items):
    print(item)


total = sum(items, Money(0))

print("\nTotal:", total)

try:
    print(Money(10) + 5)
except TypeError as error:
    print("\nError:", error)