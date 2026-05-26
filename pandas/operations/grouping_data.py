import pandas as pd

_df = pd.read_csv("./data/sample.csv")

result = _df.groupby("city")["marks"].mean()

print(result)