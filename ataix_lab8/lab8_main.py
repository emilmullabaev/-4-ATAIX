# -*- coding: utf-8 -*-
import requests
import json
import time

API_KEY = "ax <69288d-ebce9f71-a094-4cb8-8024-7c1d8ff301f3-7f4132a5413db02e35>"
BASE = "https://api.ataix.kz/api"

headers = {
    "authorization": API_KEY,
    "accept": "application/json",
    "content-type": "application/json"
}

def get_balance():
    url = f"{BASE}/user/balances"
    r = requests.get(url, headers=headers)
    return r.json()

def get_ohlcv(symbol="TRX-USDT", resolution="60", limit_hours=24):
    now = int(time.time())
    start = now - limit_hours * 3600
    url = (
        f"{BASE}/tradeview/history"
        f"?symbol={symbol}&resolution={resolution}&from={start}&to={now}"
    )
    r = requests.get(url, headers=headers)
    return r.json()

def get_symbol_info(symbol="TRX-USDT"):
    url = f"{BASE}/tradeview/symbols?symbol={symbol}"
    r = requests.get(url, headers=headers)
    return r.json()

def create_limit_order(symbol, price, quantity, side="buy", subtype="gtc"):
    url = f"{BASE}/orders"
    data = {
        "symbol": symbol.replace("-", "/"),
        "type": "limit",
        "price": price,
        "quantity": quantity,
        "side": side,
        "subType": subtype
    }
    r = requests.post(url, headers=headers, data=json.dumps(data))
    return r.json()

def get_orders():
    url = f"{BASE}/orders"
    r = requests.get(url, headers=headers)
    return r.json()

def main():
    print("=== LAB 8: ATAIX API ===\n")

    print("1. Balance:")
    print(json.dumps(get_balance(), indent=4))

    print("\n2. Symbol info TRX/USDT:")
    print(json.dumps(get_symbol_info("TRX-USDT"), indent=4))

    print("\n3. OHLCV last 24 hours:")
    print(json.dumps(get_ohlcv("TRX-USDT"), indent=4))

    print("\n4. Create test limit order:")
    order = create_limit_order("TRX-USDT", price=999, quantity=1, side="buy")
    print(json.dumps(order, indent=4))

    print("\n5. Your orders:")
    print(json.dumps(get_orders(), indent=4))


if __name__ == "__main__":
    main()
