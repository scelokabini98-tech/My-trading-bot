import os
import time
import ccxt
import requests

API_KEY = os.getenv("EXCHANGE_API_KEY")
SECRET = os.getenv("EXCHANGE_SECRET")
TG_TOKEN = os.getenv("TELEGRAM_TOKEN")
TG_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

exchange = ccxt.binance({
    "apiKey": API_KEY,
    "secret": SECRET,
    "enableRateLimit": True,
})

def send_telegram(message):
    url = f"https://api.telegram.org/bot{TG_TOKEN}/sendMessage"
    requests.post(url, json={"chat_id": TG_CHAT_ID, "text": message})

send_telegram("Cloud Trading Bot is online and monitoring BTC/USDT.")

while True:
    try:
        ticker = exchange.fetch_ticker("BTC/USDT")
        price = ticker["last"]
        print(f"BTC/USDT price: {price}")

        # Add your buy/sell rule here before enabling live orders
        time.sleep(60)
    except Exception as exc:
        send_telegram(f"Bot error: {exc}")
        time.sleep(60)
