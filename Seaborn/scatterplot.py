import seaborn as sns
import matplotlib.pyplot as plt

df=sns.load_dataset("tips")

sns.scatterplot(x="total_bill", y="tip", data=df,marker="o",color="#690152")

plt.savefig("scatter_plot.png")
plt.show()