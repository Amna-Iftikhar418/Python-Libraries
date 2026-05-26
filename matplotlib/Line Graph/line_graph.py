import matplotlib
# print(matplotlib.__version__)
import matplotlib.pyplot as plt

x = [1, 2, 3, 4]
y = [10, 20, 30, 40]

plt.plot(x,y, color="purple", linestyle=":", marker="*")
plt.show()

"""
Common colors: red,blue,green,black,yellow,purple
"""