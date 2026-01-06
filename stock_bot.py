import time
import requests
import yfinance as yf

# --- REQUIRED SETTINGS (edit these three) ---
BOT_TOKEN = "8260188799:AAEbXwlz25r5d8wpQSKevxhfqPH8cpxqNQ8"        # from @BotFather
CHAT_ID   = "5515670168"          # number from @userinfobot
STOCKS    = ["AAPL", "TSLA", "GOOGL"]    # you can change or add tickers
INTERVAL  = 3600                         # seconds between messages (3600 = 1 hour)
# --------------------------------------------


def get_price(symbol):
    """Return the latest market price from Yahoo Finance."""
    try:
        ticker = yf.Ticker(symbol)
        data = ticker.history(period="1d")
        price = float(data["Close"].iloc[-1])
        return round(price, 2)
    except Exception as e:
        print(f"Error fetching {symbol}: {e}")
        return None


def send_telegram(message):
    """Send a message to Telegram and print the response."""
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message}
    try:
        r = requests.post(url, data=payload, timeout=10)
        print("Telegram response:", r.status_code, r.text)
    except Exception as e:
        print("Error sending Telegram message:", e)


def main():
    send_telegram("🚀 Stock bot started successfully!")
    while True:
        messages = []
        for stock in STOCKS:
            price = get_price(stock)
            if price:
                messages.append(f"📊 {stock}: ${price}")
            else:
                messages.append(f"⚠️ Could not fetch {stock}")
        send_telegram("\n".join(messages))
        time.sleep(INTERVAL)


if __name__ == "__main__":
    main()