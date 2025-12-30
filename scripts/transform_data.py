import pandas as pd

# Load cleaned data
df = pd.read_csv("data/cleaned_stock_data.csv")

# Convert Close column to numeric (IMPORTANT FIX)
df["Close"] = pd.to_numeric(df["Close"], errors="coerce")

# Remove rows where Close is still invalid
df.dropna(subset=["Close"], inplace=True)

# Calculate Daily Return
df["Daily_Return"] = df["Close"].pct_change()

# 7-day Moving Average
df["MA_7"] = df["Close"].rolling(window=7).mean()

# Save transformed data
df.to_csv("data/transformed_stock_data.csv", index=False)

print("Data transformed successfully")
