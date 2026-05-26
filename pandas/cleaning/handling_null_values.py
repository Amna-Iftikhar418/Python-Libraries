import pandas as pd

_df = pd.read_csv("./data/sample.csv")

print(_df.isnull())
print(_df.isnull().sum())

# Drop null values
print(_df.dropna())

# Fill null values
_df["marks"] = _df["marks"].fillna(_df["marks"].mean())
_df["age"] = _df["age"].fillna(0)

print(_df)