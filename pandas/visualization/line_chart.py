import pandas as pd
import matplotlib.pyplot as plt

_df = pd.read_csv("./data/sample.csv")

_df["marks"].plot()

plt.show()