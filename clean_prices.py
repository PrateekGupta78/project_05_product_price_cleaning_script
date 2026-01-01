import pandas as pd
import re

# Step 1: CSV Loading
df = pd.read_csv("data/raw_prices.csv")

# Step 2: Converting prices into string
df["price"] = df["price"].astype(str)

# Step 3: Removing of Currency symbols & words
df["price"] = df["price"].apply(
    lambda x: re.sub(r"[₹$,]|INR", "", x)
)

# Step 4: Removing Extra spaces
df["price"] = df["price"].str.strip()

# Step 5: Converting in numeric
df["price"] = pd.to_numeric(df["price"], errors="coerce")

# Step 6: Removing Invalid rows
df = df.dropna(subset=["price"])

# Step 7: Saving Clean CSV
df.to_csv("data/clean_prices.csv", index=False)

print("Price cleaning completed successfully")





