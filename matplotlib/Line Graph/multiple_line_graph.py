import matplotlib.pyplot as plt
x=[1,2,3,4]
y1=[10,20,30,40]
y2=[40,30,20,10]
plt.plot(x,y1, color="red", linestyle="--", marker="^",label="Profit")
plt.plot(x,y2, color="purple", linestyle=":" , marker="o",label="Loss")
plt.legend()
plt.show()