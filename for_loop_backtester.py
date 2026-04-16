import yfinance as yf
import pandas as pd

# Create ticker
nvda = yf.Ticker("NVDA")

# Get last 1 month of data
df = nvda.history(period="1mo")

start = 1000
cash = start
assets = 0
value = cash
prev = 0

def buy(price):
    global cash, assets, value
    assets += 1
    cash -= price
    value = cash + (assets*price)
    print(f"BUY at {str(price)}")

def sell(price):
    global cash, assets, value
    assets -= 1
    cash += price
    value = cash + (assets*price)
    print(f"SELL at {str(price)}")

for index, row in df.iterrows():
    print(index, row["Close"])
    if row["Close"] > prev:
        buy(row["Close"])
    elif row["Close"] < prev:
        sell(row["Close"])
    prev = row["Close"]

print("\n")
print(f"Assets owned: {assets}")
print(f"Portfolio Value: ${round(value, 2)}")
print(f"Profit: ${round(value - start, 2)}")
