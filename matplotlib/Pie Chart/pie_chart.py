import matplotlib.pyplot as plt

sizes = [40, 30, 20, 10]
labels = ["Python", "Java", "C++", "JavaScript"]

plt.pie(sizes, labels=labels,autopct="%1.1f%%")

plt.savefig("Pie Chart/pie_chart.png")
plt.show()