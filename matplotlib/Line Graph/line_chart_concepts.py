import matplotlib
import matplotlib.pyplot as plt

# Check version
print("Matplotlib version:", matplotlib.__version__)

# Data
x = [1, 2, 3, 4]
y = [10, 20, 30, 40]

# Create figure with size control
plt.figure(figsize=(8, 5))

# Plot line with styling
plt.plot(
    x,
    y,
    color="purple",
    linestyle=":",
    marker="*",
    linewidth=2,
    markersize=10,
    label="Growth Trend"
)

# Title and labels
plt.title("Basic Line Chart Example", fontsize=14)
plt.xlabel("X Values", fontsize=12)
plt.ylabel("Y Values", fontsize=12)

# Grid for readability
plt.grid(True, linestyle="--", alpha=0.6)

# Add legend
plt.legend()

# Annotating each point (important concept)
for i in range(len(x)):
    plt.text(x[i], y[i] + 1, f"({x[i]}, {y[i]})", ha='center')

# Axis limits (control scaling)
plt.xlim(0, 5)
plt.ylim(0, 50)


plt.savefig("Line Graph/line_graph.png")
# Show plot
plt.show()

"""
Common colors: red, blue, green, black, yellow, purple
Line styles: '-', '--', '-.', ':'
Markers: 'o', '*', 's', '^', 'D'
"""