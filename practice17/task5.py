print("Naumchuk Vladyslava, IT-31")

import requests
import json
import sys

from pathlib import Path
from datetime import datetime, timezone

URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange"

cache_path = Path("cache/rates.json")

cache_path.parent.mkdir(exist_ok=True)


def get_rates():
    if cache_path.exists():
        try:
            with cache_path.open(encoding="utf-8") as f:
                cache = json.load(f)

            saved_time = datetime.fromisoformat(cache["fetched_at"])
            age = (
                datetime.now(timezone.utc) - saved_time
            ).total_seconds()

            if 0 <= age < 3600:
                print(f"source: cache (age {int(age)} s)")
                return cache["rates"]

        except (OSError, ValueError, KeyError, TypeError):
            pass

    response = requests.get(
        URL,
        params={"json": ""},
        timeout=10
    )

    response.raise_for_status()

    rates = response.json()

    cache = {
        "fetched_at": datetime.now(timezone.utc).isoformat(),
        "rates": rates
    }

    with cache_path.open("w", encoding="utf-8") as f:
        json.dump(cache, f, indent=2, ensure_ascii=False)

    print("source: api (cache saved)")

    return rates


try:
    rates = get_rates()

    print("currencies:", len(rates))

except requests.RequestException as error:
    print(f"error: {error}", file=sys.stderr)
    sys.exit(1)