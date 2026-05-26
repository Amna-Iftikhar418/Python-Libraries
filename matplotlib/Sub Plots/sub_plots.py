import matplotlib.pyplot as plt

# 2 rows, 2 columns

plt.subplot(2,2,1)
plt.plot([1,2,3],[4,5,6])
plt.title("line chart")

plt.subplot(2,2,2)
plt.bar([1,2,3],[3,2,5])
plt.title("bar chart")

plt.subplot(2,2,3)
plt.scatter([1,2,3],[3,2,5])
plt.title("scatter chart")

plt.subplot(2,2,4)
plt.hist([1,2,2,3,3,4,5])
plt.title("histogram")

plt.savefig("graph.png")

plt.show()