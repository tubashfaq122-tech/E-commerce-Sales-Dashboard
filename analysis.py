import pandas as pd

df = pd.read_csv("data/final_ecommerce.csv")

print("Minimum Date:")
print(df["order_purchase_timestamp"].min())

print("Maximum Date:")
print(df["order_purchase_timestamp"].max())

print("Missing Dates:")
print(df["order_purchase_timestamp"].isna().sum())