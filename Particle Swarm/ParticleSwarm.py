import random

# Fitness function
def fitness(x):
    return -x*x + 5*x + 20

# Initialization
n = 5
max_iter = 10

c1 = 1
c2 = 1
w = 1

x = [random.uniform(-10, 10) for i in range(n)]
v = [0 for i in range(n)]

pbest = x.copy()

# Find initial gbest
gbest = pbest[0]

for i in range(n):
    if fitness(pbest[i]) > fitness(gbest):
        gbest = pbest[i]

# PSO iterations
for iteration in range(max_iter):

    # Update pbest
    for i in range(n):
        if fitness(x[i]) > fitness(pbest[i]):
            pbest[i] = x[i]

    # Update gbest
    for i in range(n):
        if fitness(pbest[i]) > fitness(gbest):
            gbest = pbest[i]

    # Update velocity and position
    for i in range(n):

        r1 = random.random()
        r2 = random.random()

        v[i] = (w * v[i]
                + c1 * r1 * (pbest[i] - x[i])
                + c2 * r2 * (gbest - x[i]))

        x[i] = x[i] + v[i]

# Output
print("Best Position:", gbest)
print("Best Fitness:", fitness(gbest))