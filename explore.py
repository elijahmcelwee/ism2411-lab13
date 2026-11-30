"""
SELF-ASSESSMENT
---------------
1. What does a boolean filter do, in plain English?
   A boolean filter asks a yes or no question about each row.
   For example: "Is this row in the South region?"
   pandas keeps the rows where the answer is yes.
   It drops the rows where the answer is no.
   Your original data does not change.

2. What is the difference between df["revenue"] and df[["revenue"]]?
   df["revenue"] gives you one column as a Series.
   A Series is just a list of values with labels.
   df[["revenue"]] gives you a DataFrame with one column.
   A DataFrame is a full table with rows and columns.
   This matters when the next step needs a table, not a list.
   It also matters when you want more than one column.
   Then you must use double brackets, like df[["region", "revenue"]].

3. Why choose pandas over Excel for this task?
   With pandas, every step is written down in code.
   Anyone can run the same script again and get the same answer.
   It works fast, even on millions of rows.
   In Excel, you click by hand, and mistakes are easy to make.
"""

import os

import pandas as pd

# Exercise 1
print("=" * 60)
print("EXERCISE 1: Load it")
print("=" * 60)

df = pd.read_csv("data/retail_sales.csv")

print("First 5 rows:")
print(df.head())
print("\nShape:", df.shape)
print("Columns:", df.columns.tolist())
print("\nData types:")
print(df.dtypes)

# Exercise 2
print("\n" + "=" * 60)
print("EXERCISE 2: Filter by region")
print("=" * 60)

south = df[df["region"] == "South"]

print("Number of South rows:", len(south))
print(south.head())

# Exercise 3
print("\n" + "=" * 60)
print("EXERCISE 3: Top 5 by revenue")
print("=" * 60)

top5 = df.sort_values("revenue", ascending=False).head(5)
print(top5)
# Note: the index values on the left are the ORIGINAL row numbers, not 0-4,
# because sorting keeps each row's index and we did not call .reset_index().

# Exercise 4
print("\n" + "=" * 60)
print("EXERCISE 4: Two-condition filter (South AND revenue > 1000)")
print("=" * 60)

# & means AND; each condition needs its own parentheses because & is
# evaluated before == and > in Python.
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]

print("Number of rows:", len(big_south))
print(big_south.head())

# Exercise 5
print("\n" + "=" * 60)
print("EXERCISE 5: A new column (per_unit)")
print("=" * 60)

df["per_unit"] = df["revenue"] / df["quantity"]

print(df.head())
print("\nMean per-unit price:", df["per_unit"].mean())

# Exercise 6
print("\n" + "=" * 60)
print("EXERCISE 6: Unique values in region")
print("=" * 60)

print("Unique regions:")
print(df["region"].unique())
print("\nRow counts per region:")
print(df["region"].value_counts())

# Exercise 7
print("\n" + "=" * 60)
print("EXERCISE 7: Select columns")
print("=" * 60)

subset = df[["region", "product", "revenue"]]

print("Shape of subset:", subset.shape)
print(subset.head())

# Exercise 8
print("\n" + "=" * 60)
print("EXERCISE 8: Save")
print("=" * 60)

df.to_csv("data/explored.csv", index=False)

path = "data/explored.csv"
print("File exists:", os.path.exists(path))
with open(path) as f:
    print("Header row:", f.readline().strip())
