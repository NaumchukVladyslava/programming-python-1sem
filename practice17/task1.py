print("Naumchuk Vladyslava, IT-31")

import requests
import sys

URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange"

try:
    response = requests.get(URL, params={"json": ""}, timeout=10)
    response.raise_for_status()

    rates = response.json()

    print("status:", response.status_code)
    print("Content-Type:", response.headers.get("Content-Type"))
    print("currencies:", len(rates))

    for code in ("USD", "EUR"):
        currency = next(r for r in rates if r["cc"] == code)

        print(
            f'{code}: {currency["rate"]} UAH, '
            f'date: {currency["exchangedate"]}'
        )

except requests.RequestException as error:
    print(f"error: {error}", file=sys.stderr)
    sys.exit(1)