import pandas as pd

df = pd.read_csv("data/Mall_Customers.csv")

print("Dataset Shape:", df.shape)

print("\nFirst 5 Rows:")
print(df.head())