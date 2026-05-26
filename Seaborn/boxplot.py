import seaborn as sns
import matplotlib.pyplot as plt

df=sns.load_dataset("tips")


sns.boxplot(x="day", y="total_bill", data=df,color="#b30447")

plt.savefig("box_plot.png")
plt.show()