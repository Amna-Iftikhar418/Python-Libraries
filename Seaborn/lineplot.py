import seaborn as sns
import matplotlib.pyplot as plt
# df=sns.load_dataset("tips")
# print(df.head())




df = sns.load_dataset("tips")

sns.lineplot(x="total_bill", y="tip", data=df ,color="purple",marker="o")


plt.savefig("lineplot.png")
plt.show()