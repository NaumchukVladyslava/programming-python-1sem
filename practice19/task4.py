print("Naumchuk Vladyslava, IT-31")

import csv
from pathlib import Path
from task3 import Wallet


budget = 23000

wallet = Wallet("Vladyslava Naumchuk", budget)

path = Path(__file__).parent / "data" / "expenses.csv"

print("Initial balance:", wallet.balance)
print("\nExpenses:")

with path.open(encoding="utf-8") as file:
    reader = csv.reader(file, delimiter=";")

    for row in reader:
        if not row or row[0].startswith("#"):
            continue

        if len(row) != 4:
            continue

        date, category, amount, comment = row

        amount = float(amount)

        try:
            wallet.balance = wallet.balance - amount

            print(
                f"{date} | {category} | "
                f"{amount:.2f} UAH"
            )

        except ValueError:
            print("Not enough money for:", comment)
            break

print("\nFinal balance:", wallet.balance, "UAH")