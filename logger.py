import csv
import os
import time
import requests
from datetime import datetime

# logs a coins price from binance into a csv every few seconds
# no api key needed, the price endpoint is public

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "prices.csv")
URL = "https://api.binance.com/api/v3/ticker/price"


def get_price(symbol):
    # ask binance for the current price of a symbol like BTCUSDT
    r = requests.get(URL, params={"symbol": symbol})
    r.raise_for_status()
    return float(r.json()["price"])


def main(symbol="BTCUSDT", rounds=10, gap=2):
    # write the header if the file is new
    new_file = not os.path.exists(OUT)
    with open(OUT, "a", newline="") as f:
        w = csv.writer(f)
        if new_file:
            w.writerow(["time", "symbol", "price"])

        for _ in range(rounds):
            price = get_price(symbol)
            now = datetime.now().strftime("%H:%M:%S")
            w.writerow([now, symbol, price])
            f.flush()  # so i can watch the file fill up live
            print(f"{now}  {symbol}  {price}")
            time.sleep(gap)

    print(f"\ndone, saved to {OUT}")


if __name__ == "__main__":
    main()
