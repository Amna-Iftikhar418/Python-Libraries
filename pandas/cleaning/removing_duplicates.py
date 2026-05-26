import pandas as pd

_df = pd.read_csv("./data/sample.csv")

print(_df.duplicated())

_df = _df.drop_duplicates()

print(_df)