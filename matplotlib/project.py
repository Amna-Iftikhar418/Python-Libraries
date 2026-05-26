import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Month": ["Jan","Feb","Mar","Apr"],
    "Sales": [100,200,150,300]
}

df = pd.DataFrame(data)

plt.plot(df["Month"], df["Sales"],color="purple",marker="o")

plt.title("Monthly Sales")

plt.show()


# | Chart        | Use           |
# | ------------ | ------------- |
# | Line Plot    | Trends        |
# | Bar Chart    | Comparisons   |
# | Histogram    | Distribution  |
# | Scatter Plot | Relationships |
# | Pie Chart    | Percentages   |
