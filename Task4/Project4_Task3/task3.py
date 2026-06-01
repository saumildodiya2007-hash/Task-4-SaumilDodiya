import pandas as pd

# Load cleaned dataset
df = pd.read_csv("cleaned_mobile_data.csv")

print("EDA REPORT")
print("=" * 50)

# Statistical Summary
print("\nSTATISTICAL SUMMARY")
print(df.describe())

# Average Price
print("\nAVERAGE PRICE")
print(df["price"].mean())

# Highest Price
print("\nHIGHEST PRICE")
print(df["price"].max())

# Lowest Price
print("\nLOWEST PRICE")
print(df["price"].min())

# Average RAM
print("\nAVERAGE RAM")
print(df["ram_gb"].mean())

# Average Storage
print("\nAVERAGE STORAGE")
print(df["storage_gb"].mean())

# Brand Count
print("\nBRAND COUNT")
print(df["brand"].value_counts())

print("\nEDA COMPLETED SUCCESSFULLY")