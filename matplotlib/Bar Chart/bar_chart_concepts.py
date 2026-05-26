import matplotlib.pyplot as plt

students = ["Ali", "Sara", "John"]
marks = [90, 80, 95]

plt.figure(figsize=(8, 5))

bars = plt.bar(students,marks, color=["purple", "blue", "green"], width=0.2, edgecolor="black")

# Title and labels
plt.title("Student Marks Analysis", fontsize=14)
plt.xlabel("Students", fontsize=12)
plt.ylabel("Marks", fontsize=12)

# Grid for better readability
plt.grid(axis='y', linestyle='--', alpha=0.8)

# Add values on top of bars (important concept)
for bar in bars:
    height = bar.get_height()
    
    plt.text(  #plt.text(x_position, y_position, text)
        bar.get_x() + bar.get_width()/2,
        height + 1,
        f"{height}",
        ha='center',
        fontsize=10
    )

# Y-axis limit for spacing
plt.ylim(0, 100)


plt.savefig("Bar Chart/bar_chart.png")
# Show plot
plt.show()