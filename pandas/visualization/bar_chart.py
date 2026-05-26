import pandas as pd
import matplotlib.pyplot as plt

_df = pd.read_csv("./data/sample.csv")

_df.plot(kind="bar", x="name", y="marks")

plt.show()