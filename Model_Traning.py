import numpy as np
import matplotlib.pyplot as plt

grid_size = 5
gamma = 0.9

# Reward grid
# -1  means normal cell
# -10 means trap
# +10 means goal
rewards = np.array([
    [-1,  -1,  -1, -1, 10],
    [-1, -1,  -1, -1, -1],
    [-1,  -1,  -10, -1, -1],
    [-1, -1, -1, -1, -1], 
    [-10, -1, -1, -1, -1]
])
print("Reward Grid:")
print(rewards)

# Visualizing the grid 
plt.figure(figsize=(5, 5))
plt.imshow(rewards)
plt.colorbar(label="Reward")
plt.title("Reward Grid")

for i in range(grid_size):
    for j in range(grid_size):
        plt.text(j, i, rewards[i, j], ha='center', va='center', fontsize=14)

plt.xticks(range(grid_size))
plt.yticks(range(grid_size))
plt.show()