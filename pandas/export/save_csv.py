import pandas as pd

_df = pd.read_csv("./data/sample.csv")

_df.to_csv("./data/output.csv", index=False)

print("CSV saved successfully")