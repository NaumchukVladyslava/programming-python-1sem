print("Naumchuk Vladyslava, IT-31")

import requests
import sys
from pathlib import Path

URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange"
# URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/not-found"
CSV_PATH = Path("data/expenses.csv")


def get_total():
    total = 0.0

    with CSV_PATH.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()

            if not line or line.startswith("#"):
                continue

            parts = line.split(";")

            if len(parts) != 4:
                continue

            try:
                total += float(parts[2].replace(",", "."))
            except ValueError:
                continue

    return total


def get_rate(code):
    response = requests.get(
        URL,
        params={"valcode": code, "json": ""},
        # timeout=0.001
        timeout=10

    )

    response.raise_for_status()

    data = response.json()

    return data[0]["rate"], data[0]["exchangedate"]


try:
    total = get_total()

    usd_rate, rate_date = get_rate("USD")
    eur_rate, _ = get_rate("EUR")

    usd = total / usd_rate
    eur = total / eur_rate

    print("rate date:", rate_date)
    print(f"total: {total:.2f} UAH = {usd:.2f} USD = {eur:.2f} EUR")

# except requests.RequestException as error:
#     print(f"error: {error}", file=sys.stderr)
#     sys.exit(1)

except requests.Timeout:
    print("error: request timed out", file=sys.stderr)
    sys.exit(1)

except requests.ConnectionError:
    print("error: no internet connection", file=sys.stderr)
    sys.exit(1)

except requests.HTTPError as error:
    print(
        f"error: HTTP {error.response.status_code}",
        file=sys.stderr
    )
    sys.exit(1)

except requests.RequestException as error:
    print(f"error: {error}", file=sys.stderr)
    sys.exit(1)