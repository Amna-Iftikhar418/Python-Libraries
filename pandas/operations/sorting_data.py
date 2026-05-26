import pandas as pd

_df = pd.read_csv("../data/sample.csv")

print(_df.sort_values(by="marks"))
print(_df.sort_values(by="marks", ascending=False))