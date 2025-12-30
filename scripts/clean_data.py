import pandas as pd

# Read raw data
df = pd.read_csv("data/raw_stock_data.csv")

# Reset index to make Date a column
df.reset_index(inplace=True)

# Rename index column properly (safety)
df.rename(columns={"index": "Date"}, inplace=True)

# Convert Date to datetime
df["Date"] = pd.to_datetime(df["Date"])

# Remove missing values
df.dropna(inplace=True)

# Save cleaned data
df.to_csv("data/cleaned_stock_data.csv", index=False)

print("Data cleaned successfully")
