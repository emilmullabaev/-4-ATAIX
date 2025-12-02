import requests
import json

url = "https://api.ataix.kz/api/user/balances"

headers = {
    "authorization": "ax <69288d-ebce9f71-a094-4cb8-8024-7c1d8ff301f3-7f4132a5413db02e35>",
    "accept": "application/json",
}

resp = requests.get(url, headers=headers)

print("STATUS:", resp.status_code)
print()
print("RAW TEXT:")
print(resp.text)

try:
    print("\nJSON PARSED:")
    print(json.dumps(resp.json(), indent=4))
except:
    print("\nJSON PARSE FAILED")
