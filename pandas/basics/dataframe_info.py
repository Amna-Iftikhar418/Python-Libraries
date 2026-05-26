import pandas as pd

_df = pd.read_csv("./data/sample.csv")

print(_df.head())
print(_df.tail())
print(_df.info())
print(_df.describe())
print(_df.shape)
print(_df.columns)
print(_df.isnull().sum())