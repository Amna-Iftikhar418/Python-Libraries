import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
data = np.random.rand(10, 12)

df = pd.DataFrame(data)


row_labels = [f'Row {i+1}' for i in range(10)]
col_labels = [f'Column {j+1}' for j in range(12)]
df = pd.DataFrame(data, index=row_labels, columns=col_labels)


plt.figure(figsize=(10, 8))
sns.heatmap(df, annot=True, cmap='viridis', fmt=".2f", linewidths=.2, linecolor='red')
plt.title('Sample Heat Map of Random Data')
plt.xlabel('Columns')
plt.ylabel('Rows')
plt.savefig("Sample_heatmap.png")
plt.show()