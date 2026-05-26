import numpy as np
import matplotlib.pyplot as plt

students = ["Ali", "Sara", "John"]
math_marks = [90, 80, 95]
science_marks = [85, 88, 92]

x = np.arange(len(students))
width = 0.35

plt.bar(x - width/2, math_marks, width, label="Math")
plt.bar(x + width/2, science_marks, width, label="Science")

plt.xticks(x, students)
plt.legend()
plt.title("Marks Comparison")

plt.show()