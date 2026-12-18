# ChatGPT wrote the stock request and report helpers based on the class example.
# https://github.com/s2t2/my-first-app-fall-2026/blob/main/app/stocks.py
import os
import re
from io import StringIO

import pandas as pd
import requests
from dotenv import load_dotenv

load_dotenv()


def format_usd(price):
    return f"${price:,.2f}"


def clean_symbol(symbol):
    symbol = symbol.strip().upper()
    if not re.fullmatch(r"[A-Z][A-Z0-9]{0,9}([.-][A-Z0-9]{1,4})?", symbol):
        raise ValueError("Enter a ticker such as IBM.")
    return symbol


def read_prices(csv_text):
    try:
        prices = pd.read_csv(StringIO(csv_text), usecols=["timestamp", "adjusted_close"])
    except ValueError:
        raise ValueError("No prices returned. Check the symbol and API access.") from None

    prices["timestamp"] = pd.to_datetime(prices["timestamp"], errors="coerce")
    prices["adjusted_close"] = pd.to_numeric(prices["adjusted_close"], errors="coerce")
    prices = prices.dropna()
    prices = prices[prices["adjusted_close"].between(0, float("inf"), inclusive="neither")]
    prices = prices.drop_duplicates("timestamp").sort_values("timestamp")
    if len(prices) < 2:
        raise ValueError("The report needs at least two trading days.")
    return prices


def fetch_stocks_csv(symbol):
    symbol = clean_symbol(symbol)
    key = os.getenv("ALPHAVANTAGE_API_KEY", "").strip()
    if not key:
        raise ValueError("An API key is needed for live prices.")

    params = {
        "function": "TIME_SERIES_DAILY_ADJUSTED",
        "symbol": symbol,
        "datatype": "csv",
        "apikey": key
    }
    try:
        response = requests.get("https://www.alphavantage.co/query", params=params, timeout=10, allow_redirects=False)
        response.raise_for_status()
    except requests.RequestException:
        # The original error may include the key in the URL.
        raise ValueError("Could not reach the stock service. Please try again later.") from None

    # Some errors come back as messages even when the request succeeds.
    if response.text.lstrip().startswith("{"):
        raise ValueError("No prices returned. Check the symbol, API access and request limit.")
    return read_prices(response.text)


if __name__ == "__main__":
    symbol = input("Stock symbol: ")
    try:
        prices = fetch_stocks_csv(symbol)
        print(prices.tail(10).to_string(index=False))
        print("Latest adjusted close:", format_usd(prices["adjusted_close"].iloc[-1]))
    except ValueError as error:
        print(error)
