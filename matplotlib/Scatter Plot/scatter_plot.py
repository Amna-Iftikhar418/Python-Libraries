import matplotlib.pyplot as plt

x = [1,2,3,4,5]
y = [10,15,13,17,20]

plt.scatter(x, y,color="red",s=100)
plt.grid()

plt.savefig("Scatter Plot/scatter_plot.png")
plt.show()