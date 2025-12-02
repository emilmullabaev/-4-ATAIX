import requests
import json
import time

API_KEY = "ax <69288d-ebce9f71-a094-4cb8-8024-7c1d8ff301f3-7f4132a5413db02e35>"
BASE = "https://api.ataix.kz/api"

headers = {
    "authorization": API_KEY,
    "accept": "application/json"
}

def get_ohlcv(symbol="TRX-USDT", resolution="60", hours=24):
    now = int(time.time())
    start = now - hours * 3600

    url = f"{BASE}/tradeview/history?symbol={symbol}&resolution={resolution}&from={start}&to={now}"
    r = requests.get(url, headers=headers)
    return r

if __name__ == "__main__":
    r = get_ohlcv()
    print("STATUS:", r.status_code)
    print(json.dumps(r.json(), indent=4))
