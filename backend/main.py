from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests
import threading
import time

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------------------------
# GLOBAL STATE
# Wallet Virtual Money
# ----------------------------

wallet = {
    "usdt": 10000,
    "btc": 0
}

trade_history = []
last_price = None
bot_running = False


# ----------------------------
# BINANCE PRICE
# BINANCE PUBLIC API CONNECTION
# ----------------------------

def fetch_price():
    url = "https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT"
    response = requests.get(url, timeout=5)
    return float(response.json()["price"])


# ----------------------------
# PAPER TRADING LOGIC
# ----------------------------

def simulate_trade(price):
    global last_price, wallet

    # NO Condition matches
    action = "HOLD"

    if last_price is not None:
        
        
        # BUY Condition
        if price > last_price and wallet["usdt"] >= 100:
            btc = 100 / price
            wallet["btc"] += btc
            wallet["usdt"] -= 100
            action = "BUY"
            
        # SELL Condition
        elif price < last_price and wallet["btc"] > 0:
            wallet["usdt"] += wallet["btc"] * price
            wallet["btc"] = 0
            action = "SELL"

    last_price = price

    trade = {
        "price": price,
        "action": action,
        "wallet": {
            "usdt": round(wallet["usdt"], 2),
            "btc": round(wallet["btc"], 6)
        }
    }
    # TRADE History
    trade_history.append(trade)
    return trade


# ----------------------------
# AUTO TRADE THREADING
# ----------------------------

def auto_trade_loop():
    global bot_running

    while True:
        if bot_running:
            try:
                price = fetch_price()
                simulate_trade(price)
                print("Trade executed at:", price)
            except Exception as e:
                print("Trade error:", e)

        time.sleep(5)


# START THREAD ONCE
threading.Thread(target=auto_trade_loop, daemon=True).start()


# ----------------------------
# API ROUTES
# ----------------------------

@app.get("/price")
def price():
    return {"price": fetch_price()}


@app.get("/start")
def start_bot():
    global bot_running
    bot_running = True
    return {"status": "Bot started"}


@app.get("/stop")
def stop_bot():
    global bot_running
    bot_running = False
    return {"status": "Bot stopped"}


@app.get("/status")
def status():
    return {"running": bot_running}


@app.get("/balance")
def balance():
    return wallet


@app.get("/trades")
def trades():
    return trade_history[-20:]


@app.get("/trade")
def manual_trade():
    price = fetch_price()
    return simulate_trade(price)