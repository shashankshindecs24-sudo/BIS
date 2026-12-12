
import random

# Fitness function
def fitness(x):
    return -x*x + 5*x + 20

# Initialization
n = 10
max_iter = 50

# Generate wolves
wolves = [random.uniform(-10, 10) for i in range(n)]

# GWO algorithm
for iteration in range(max_iter):

    # Find alpha, beta and delta wolves
    sorted_wolves = sorted(wolves, key=fitness, reverse=True)

    alpha = sorted_wolves[0]
    beta = sorted_wolves[1]
    delta = sorted_wolves[2]

    # Calculate a
    a = 2 - iteration * (2 / max_iter)

    # Update position of each wolf
    for i in range(n):

        r1 = random.random()
        r2 = random.random()
        A1 = 2*a*r1 - a
        C1 = 2*r2
        D_alpha = abs(C1*alpha - wolves[i])
        X1 = alpha - A1*D_alpha

        r1 = random.random()
        r2 = random.random()
        A2 = 2*a*r1 - a
        C2 = 2*r2
        D_beta = abs(C2*beta - wolves[i])
        X2 = beta - A2*D_beta

        r1 = random.random()
        r2 = random.random()
        A3 = 2*a*r1 - a
        C3 = 2*r2
        D_delta = abs(C3*delta - wolves[i])
        X3 = delta - A3*D_delta

        wolves[i] = (X1 + X2 + X3) / 3

# Find final best wolf
best = max(wolves, key=fitness)

# Output
print("Number of Wolves:", n)
print("Alpha Wolf:", best)
print("Best Fitness:", fitness(best))