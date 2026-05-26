import pandas as pd

_df = pd.read_csv("./data/sample.csv")

# print(_df["name"])
# print(_df[["name", "marks"]])

print(_df.loc[0])
print(_df.iloc[0:2])