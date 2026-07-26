import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales.csv")
print(df.head())
print(df.info())
print(df.describe())
print(df.isnull().sum())
print(df.duplicated().sum())
print(df["price"].sum())
print(df["price"].mean())
print(df.sort_values("price", ascending=False).head(1))
sales = df.groupby("city")["price"].sum()
print(sales)
sales.plot(kind="bar")
plt.title("Sales by City")
plt.show()