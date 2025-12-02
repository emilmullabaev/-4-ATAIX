import requests
import json

API_KEY = "ax <69288d-ebce9f71-a094-4cb8-8024-7c1d8ff301f3-7f4132a5413db02e35>"
BASE = "https://api.ataix.kz/api"

headers = {
    "authorization": API_KEY,
    "accept": "application/json",
    "content-type": "application/json"
}

def create_limit_order():
    url = f"{BASE}/orders"
    data = {
        "symbol": "TRX/USDT",
        "type": "limit",
        "price": 999,
        "quantity": 1,
        "side": "buy",
        "subType": "gtc"
    }
    r = requests.post(url, headers=headers, data=json.dumps(data))
    return r

if __name__ == "__main__":
    r = create_limit_order()
    print("STATUS:", r.status_code)
    print(json.dumps(r.json(), indent=4))
