import pandas as pd
import numpy as np

arr = np.array([10, 20, 30, 40])

_df = pd.DataFrame(arr, columns=["Numbers"])

print(_df)