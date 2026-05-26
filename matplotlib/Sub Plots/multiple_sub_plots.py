import matplotlib.pyplot as plt

fig, ax = plt.subplots(2,2)


fig.suptitle("Four Graphs")


ax[0,0].plot([1,2,3],[1,4,9],color="blue")
ax[0,0].set_title("Line graph")


ax[0,1].bar([1,2,3],[3,2,5],color="purple")
ax[0,1].set_title("Bar graph")


ax[1,0].scatter([1,2,3],[6,7,8],color="orange",s=40)
ax[1,0].set_title("Scatter graph")
ax[1,0].grid(True,alpha=0.6)

ax[1,1].hist([1,2,3,3,4,4],color="green")
ax[1,1].set_title("Hist graph")


plt.tight_layout()
plt.savefig("Sub Plots/sub plot.png",dpi=300,bbox_inches="tight")
plt.show()