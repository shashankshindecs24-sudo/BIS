
import random

# Fitness function
def fitness(x):
    return -x*x + 5*x + 20

# Initialization
n = 10
max_iter = 50
pa = 0.25

# Generate initial nests
nests = [random.uniform(-10, 10) for i in range(n)]

# Find best nest
best = max(nests, key=fitness)

# Cuckoo Search
for iteration in range(max_iter):

    for i in range(n):

        # Generate new cuckoo using Levy flight
        step = random.gauss(0, 1)
        new_nest = nests[i] + step

        # Select random nest
        j = random.randint(0, n-1)

        # Replace nest if new solution is better
        if fitness(new_nest) > fitness(nests[j]):
            nests[j] = new_nest

    # Abandon some nests
    for i in range(n):
        if random.random() < pa:
            nests[i] = random.uniform(-10, 10)

    # Update best nest
    current_best = max(nests, key=fitness)

    if fitness(current_best) > fitness(best):
        best = current_best

# Output
print("Number of Nests:", n)
print("Best Solution:", best)
print("Best Fitness:", fitness(best))