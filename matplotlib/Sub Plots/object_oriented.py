import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(8,5))

x = [1,2,3]
y = [4,5,6]

ax.plot(x, y)

ax.set_title("Line Graph")
ax.set_xlabel("X Axis")
ax.set_ylabel("Y Axis")

ax.grid()

plt.show()