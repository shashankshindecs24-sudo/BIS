import random

# Fitness Function
def fitness(chromosome):
    x = int("".join(map(str, chromosome)), 2)
    return x * x


# Selection - Tournament Selection
def selection(population):
    t = random.sample(population, 2)

    if fitness(t[0]) > fitness(t[1]):
        return t[0]
    else:
        return t[1]


# Single Point Crossover
def crossover(p1, p2):
    point = random.randint(1, len(p1) - 1)

    c1 = p1[:point] + p2[point:]
    c2 = p2[:point] + p1[point:]

    return c1, c2


# Bit Flip Mutation
def mutation(child):
    for i in range(len(child)):
        if random.random() < mutation_rate:
            child[i] = 1 - child[i]

    return child


# Parameters
N = 10
L = 5
generations = 100
crossover_rate = 0.8
mutation_rate = 0.01

# Initialize Population
population = []

for i in range(N):
    chromosome = [random.randint(0, 1) for j in range(L)]
    population.append(chromosome)

best = None
best_fitness = float('-inf')

# Genetic Algorithm
for g in range(generations):

    # Fitness Evaluation
    for chromosome in population:
        f = fitness(chromosome)

        if f > best_fitness:
            best = chromosome.copy()
            best_fitness = f

    new_population = []

    while len(new_population) < N:

        # Selection
        p1 = selection(population)
        p2 = selection(population)

        # Crossover
        if random.random() < crossover_rate:
            c1, c2 = crossover(p1, p2)
        else:
            c1 = p1.copy()
            c2 = p2.copy()

        # Mutation
        c1 = mutation(c1)
        c2 = mutation(c2)

        new_population.append(c1)
        new_population.append(c2)

    population = new_population[:N]


# Output Best Solution
x = int("".join(map(str, best)), 2)

print("Best chromosome:", best)
print("Best solution:", x)
print("Maximum fitness:", best_fitness)