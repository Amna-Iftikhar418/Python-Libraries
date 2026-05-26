import pandas as pd

_df = pd.read_csv("./data/sample.csv")

print("Average Marks:")
print(_df["marks"].mean())

print("Top Student:")
print(_df[_df["marks"] == _df["marks"].max()])