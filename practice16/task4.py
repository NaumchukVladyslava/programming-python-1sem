print("Naumchuk Vladyslava, IT-31")

import json
from datetime import date

data = {"owner": "Naumchuk Vladyslava", "created": date(2026, 12, 4), "amount": 120.5}

# 1)проблема
try:
    json.dumps(data)
except TypeError as e:
    print("TypeError:", e)


# 2)спосіб 1: default=
def date_to_str(obj):
    if isinstance(obj, date):
        return obj.isoformat()
    raise TypeError(f"cannot serialize {type(obj).__name__}")


text = json.dumps(data, default=date_to_str, ensure_ascii=False)
print("way 1:", text)
back = json.loads(text)
print("way 1 equal:", back == data, "| created type:", type(back["created"]).__name__)


# 3)спосіб 2: власні функції туди й назад
def encode_dates(obj):
    return {k: (v.isoformat() if isinstance(v, date) else v) for k, v in obj.items()}


def decode_dates(obj, keys):
    result = dict(obj)
    for k in keys:
        result[k] = date.fromisoformat(result[k])
    return result


text2 = json.dumps(encode_dates(data), ensure_ascii=False)
print("way 2:", text2)
back2 = decode_dates(json.loads(text2), ["created"])
print("way 2 equal:", back2 == data, "| created type:", type(back2["created"]).__name__)