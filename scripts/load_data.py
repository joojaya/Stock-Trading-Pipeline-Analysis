import pandas as pd
import sqlite3

df = pd.read_csv("data/transformed_stock_data.csv")

conn = sqlite3.connect("stock_market.db")

df.to_sql("stock_prices", conn, if_exists="replace", index=False)

conn.close()

print("Data loaded into SQLite database")
