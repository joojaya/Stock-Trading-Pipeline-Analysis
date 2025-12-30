import yfinance as yf
import pandas as pd

# Select stock (Indian or US)
stock_symbol = "TCS.NS"   # Example: TCS (India)

# Fetch last 1 year data
df = yf.download(stock_symbol, period="1y")

# Save raw data
df.to_csv("data/raw_stock_data.csv")

print("Data collected from Yahoo Finance")
