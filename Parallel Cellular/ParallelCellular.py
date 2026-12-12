
import random

def fitness(x):
    return x*x - 4*x + 4

# Initialize parameters
rows = 10
cols = 10
iterations = 100

# Initialize population
grid = [[random.uniform(-10, 10) for j in range(cols)]
        for i in range(rows)]

best_solution = 0
best_fitness = float('inf')

# PCA iterations
for it in range(iterations):

    new_grid = [[0 for j in range(cols)] for i in range(rows)]

    for i in range(rows):
        for j in range(cols):

            f = fitness(grid[i][j])

            if f < best_fitness:
                best_fitness = f
                best_solution = grid[i][j]

            # Find 3x3 neighborhood
            total = 0
            count = 0

            for x in range(max(0, i-1), min(rows, i+2)):
                for y in range(max(0, j-1), min(cols, j+2)):
                    total += grid[x][y]
                    count += 1

            # Update cell
            new_grid[i][j] = total / count

    grid = new_grid

# Check final population
for i in range(rows):
    for j in range(cols):
        f = fitness(grid[i][j])

        if f < best_fitness:
            best_fitness = f
            best_solution = grid[i][j]

# Final output
print("Grid Size:", rows, "x", cols)
print("Number of Cells:", rows * cols)
print("Best Solution:", round(best_solution, 4))
print("Minimum Fitness:", round(best_fitness, 4))
