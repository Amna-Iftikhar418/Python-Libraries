# Main Data Structures in Pandas

import pandas as pd


# 1. SERIES (1D - One Dimensional Data Structure)
# A Series is like a single column in a table.
# It is a one-dimensional labeled array.
# It can store any data type (int, float, string, etc.)

print("\n===== SERIES EXAMPLE =====")

s = pd.Series([10, 20, 30, 40])

print("Series Data:")
print(s)

# Key properties of Series:
print("\nIndex of Series:")
print(s.index)

print("\nValues in Series:")
print(s.values)

print("\nType of Series object:")
print(type(s))


# 2. DATAFRAME (2D - Two Dimensional Data Structure)
# A DataFrame is a table (like Excel sheet or SQL table).
# It has rows and columns.
# Each column is a Series.
# Most real-world AI/ML datasets are stored in DataFrames.

print("\n===== DATAFRAME EXAMPLE =====")

data = {
    "name": ["Ali", "Seyhan", "Ayesha"],
    "age": [17, 24, 18],
    "marks": [445, 563, 535]
}

df = pd.DataFrame(data)

print("DataFrame:")
print(df)

# Key properties of DataFrame:
print("\nShape of DataFrame (rows, columns):")
print(df.shape)

print("\nColumn names:")
print(df.columns)

print("\nData types of each column:")
print(df.dtypes)

print("\nBasic statistical summary:")
print(df.describe())

print("\nFirst rows of DataFrame:")
print(df.head())


# IMPORTANT CONCEPT
# Series = 1 column (1D)
# DataFrame = multiple Series combined (2D table)

print("\n===== RELATIONSHIP =====")
print("Each column in a DataFrame is a Series:")
print(type(df["name"]))