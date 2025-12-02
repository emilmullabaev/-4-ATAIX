import requests
import json
import time

# ============================
# 0. Настройки
# ============================
API_KEY = "ax <69288d-ebce9f71-a094-4cb8-8024-7c1d8ff301f3-7f4132a5413db02e35>"
BASE = "https://api.ataix.kz/api"

headers = {
    "authorization": API_KEY,
    "accept": "application/json",
    "content-type": "application/json"
}


# ============================
# 1. Баланс пользователя
# ============================
def get_balance():
    url = f"{BASE}/user/balances"
    r = requests.get(url, headers=headers)
    return r.json()


# ============================
# 2. Информация о торговом символе
# ============================
def get_symbol_info(symbol="TRX-USDT"):
    url = f"{BASE}/tradeview/symbols?symbol={symbol}"
    r = requests.get(url, headers=headers)
    return r.json()


# ============================
# 3. OHLCV (candles)
# ============================
def get_ohlcv(symbol="TRX-USDT", resolution="60", hours=24):
    now = int(time.time())
    _from = now - hours * 3600

    url = (
        f"{BASE}/tradeview/history"
        f"?symbol={symbol}&resolution={resolution}&from={_from}&to={now}"
    )
    r = requests.get(url, headers=headers)
    return r.json()


# ============================
# 4. Создание лимитного ордера
# ============================
def create_limit_order(symbol, price, quantity, side="buy", subtype="gtc"):
    url = f"{BASE}/orders"

    data = {
        "symbol": symbol.replace("-", "/"),  # API требует формат TRX/USDT
        "type": "limit",
        "price": price,
        "quantity": quantity,
        "side": side,
        "subType": subtype
    }

    r = requests.post(url, headers=headers, data=json.dumps(data))
    return r.json()


# ============================
# 5. Получить открытые ордера
# ============================
def get_orders():
    url = f"{BASE}/orders"
    r = requests.get(url, headers=headers)
    return r.json()


# ============================
# 6. Главная программа
# ============================
def main():
    print("=== ЛАБА №8 по ТБ: ATAIX API ===\n")

    # 1. Баланс
    print("1. Баланс пользователя:")
    print(json.dumps(get_balance(), indent=4), "\n")

    # 2. Информация о паре TRX/USDT
    print("2. Информация о TRX/USDT:")
    print(json.dumps(get_symbol_info("TRX-USDT"), indent=4), "\n")

    # 3. OHLCV график
    print("3. OHLCV за 24 часа:")
    print(json.dumps(get_ohlcv("TRX-USDT"), indent=4), "\n")

    # 4. Создание ордера
    print("4. Тестовый лимитный ордер:")
    test_order = create_limit_order("TRX-USDT", price=1000, quantity=1, side="buy")
    print(json.dumps(test_order, indent=4), "\n")

    # 5. Список твоих ордеров
    print("5. Текущие ордера:")
    print(json.dumps(get_orders(), indent=4), "\n")


if __name__ == "__main__":
    main()
