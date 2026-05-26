import matplotlib.pyplot as plt

data = [1,2,2,3,3,3,4,4,5]

plt.hist(data,edgecolor="green",color="pink")

plt.savefig("Histogram/histogram.png")
plt.show()

# A histogram shows:

# how often values occur
# frequency distribution of data