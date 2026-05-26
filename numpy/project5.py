# Dice Simulator
import numpy as np

dice = np.random.randint(1, 7, 10)

print(dice)

print("Average:", np.mean(dice))