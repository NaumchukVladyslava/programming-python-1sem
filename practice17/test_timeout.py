import requests

try:
    requests.get("https://httpbin.org/delay/5", timeout=0.5)

except requests.Timeout:
    print("error: request timed out")

except requests.RequestException as error:
    print(f"other error: {error}")