import pandas as pd

_df = pd.read_csv("./data/sample.csv")

# Rename column
_df.rename(columns={"marks": "score"}, inplace=True)

# Add new column
_df["status"] = "Pass"

# Delete column
_df.drop(columns=["age"], inplace=True)

print(_df)