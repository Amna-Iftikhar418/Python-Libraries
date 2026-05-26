import pandas as pd

_df = pd.read_csv("./data/sample.csv")

print(_df["marks"].sum())
print(_df["marks"].mean())
print(_df["marks"].max())
print(_df["marks"].min())
print(_df["marks"].count())