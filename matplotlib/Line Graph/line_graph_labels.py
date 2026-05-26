import matplotlib
# print(matplotlib.__version__)
import matplotlib.pyplot as plt

x = [1, 2, 3, 4]
y = [10, 20, 30, 40]

plt.plot(x,y ,color="red" ,linestyle="-." , marker="o") # dash dot style
plt.xlabel("Time")
plt.ylabel("Score")
plt.title("Student Performance")
plt.show()

"""
| Style | Meaning  |
| ----- | -------- |
| `-`   | solid    |
| `--`  | dashed   |
| `:`   | dotted   |
| `-.`  | dash-dot |

"""