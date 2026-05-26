import pandas as pd

_df = pd.read_csv("./data/sample.csv")

print(_df[_df["marks"] > 80])
print(_df[_df["city"] == "Lahore"])