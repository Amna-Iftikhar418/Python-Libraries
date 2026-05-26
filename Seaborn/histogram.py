import seaborn as sns
import matplotlib.pyplot as plt

df=sns.load_dataset("tips")


sns.histplot(df["total_bill"])


plt.savefig("histogram.png")
plt.show()