import requests
import json

API_KEY = "ax <69288d-ebce9f71-a094-4cb8-8024-7c1d8ff301f3-7f4132a5413db02e35>"
BASE = "https://api.ataix.kz/api"

headers = {
    "authorization": API_KEY,
    "accept": "application/json",
    "content-type": "application/json"
}

def get_orderbook(symbol="TRX/USDT"):
    url = f"{BASE}/orderbook?symbol={symbol}"
    r = requests.get(url, headers=headers)
    return r

def main():
    print("=== TEST ORDERBOOK ===")
    r = get_orderbook()

    print("STATUS:", r.status_code)
    
    try:
        data = r.json()
        print(json.dumps(data, indent=4))
    except:
        print("RAW RESPONSE:")
        print(r.text)

if __name__ == "__main__":
    main()
