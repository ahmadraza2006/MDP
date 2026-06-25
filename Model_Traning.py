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

# Initialize value function
V = np.zeros((grid_size, grid_size))
print("Initial Value Function:")
print(V)

#define possible actions
actions ={"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
print("Available Actions:")
for action, movement in actions.items():
    print(action, movement)

def is_valid_state(row, col):
    return 0 <= row < grid_size and 0 <= col < grid_size

def value_iteration(V, rewards, gamma, iterations=20):
    for iteration in range(iterations):
        new_V = np.copy(V)

        for i in range(grid_size):
            for j in range(grid_size):
                possible_values = []

                for action_name, action in actions.items():
                    ni = i + action[0]
                    nj = j + action[1]

                    if is_valid_state(ni, nj):
                        value = rewards[ni, nj] + gamma * V[ni, nj]
                        possible_values.append(value)

                if possible_values:
                    new_V[i, j] = max(possible_values)

        V = new_V

    return V

#run the value iteration algorithm
V = np.zeros((grid_size, grid_size))
V = value_iteration(V, rewards, gamma, iterations=20)

print("Final Value Function after Value Iteration:")
print(np.round(V, 2))

# visualising the value function
plt.figure(figsize=(5, 5))
plt.imshow(V)
plt.colorbar(label="State Value")
plt.title("Value Function")

for i in range(grid_size):
    for j in range(grid_size):
        plt.text(j, i, round(V[i, j], 2), ha='center', va='center', fontsize=12)

# visualizing the policy using arrwos
plt.xticks(range(grid_size))
plt.yticks(range(grid_size))
plt.show()

arrow_map = {
    "U": "↑",
    "D": "↓",
    "L": "←",
    "R": "→"
}

plt.figure(figsize=(5, 5))
plt.imshow(V)
plt.colorbar(label="State Value")
plt.title("Policy Arrows")

for i in range(grid_size):
    for j in range(grid_size):
        arrow = arrow_map.get(policy[i, j], "")
        plt.text(j, i, arrow, ha='center', va='center', fontsize=24)

plt.xticks(range(grid_size))
plt.yticks(range(grid_size))
plt.show()