# Student Marks Analysis System
import numpy as np

marks = np.array([78, 45, 90, 33, 67, 89, 50])

print("All Marks:", marks)

print("Average:", np.mean(marks))

print("Highest:", np.max(marks))

print("Lowest:", np.min(marks))

print("Failed Students:", marks[marks < 40])