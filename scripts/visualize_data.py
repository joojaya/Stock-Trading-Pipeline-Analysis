import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/transformed_stock_data.csv")

plt.figure()
plt.plot(df["Date"], df["Close"], label="Close Price")
plt.plot(df["Date"], df["MA_7"], label="7-Day MA")

plt.legend()
plt.xticks(rotation=45)
plt.title("Stock Price Trend")
plt.xlabel("Date")
plt.ylabel("Price")

plt.show()
