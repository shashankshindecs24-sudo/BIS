
import random

# User input
n = int(input("Enter number of cities: "))

distance = []

print("Enter distance matrix:")
for i in range(n):
    row = list(map(int, input().split()))
    distance.append(row)

m = int(input("Enter number of ants: "))
max_iter = int(input("Enter maximum iterations: "))

alpha = 1
beta = 2
rho = 0.5
Q = 100

# Initialize pheromone
pheromone = [[1 for j in range(n)] for i in range(n)]

bestTour = None
bestDistance = float('inf')

# ACO algorithm
for iteration in range(max_iter):

    tours = []
    lengths = []

    # Construct tours
    for k in range(m):

        tour = []
        visited = []

        current = random.randint(0, n-1)
        tour.append(current)
        visited.append(current)

        while len(visited) < n:

            values = []
            cities = []

            for j in range(n):
                if j not in visited:

                    eta = 1 / distance[current][j]
                    value = (pheromone[current][j] ** alpha) * (eta ** beta)

                    values.append(value)
                    cities.append(j)

            total = sum(values)
            probabilities = [v / total for v in values]

            nextCity = random.choices(cities, weights=probabilities)[0]

            tour.append(nextCity)
            visited.append(nextCity)
            current = nextCity

        tour.append(tour[0])
        tours.append(tour)

    # Calculate distance
    for tour in tours:

        L = 0

        for j in range(n):
            L += distance[tour[j]][tour[j+1]]

        lengths.append(L)

        if L < bestDistance:
            bestDistance = L
            bestTour = tour.copy()

    # Pheromone evaporation
    for i in range(n):
        for j in range(n):
            pheromone[i][j] *= (1-rho)

    # Pheromone deposition
    for k in range(m):
        for j in range(n):

            a = tours[k][j]
            b = tours[k][j+1]

            pheromone[a][b] += Q / lengths[k]
            pheromone[b][a] += Q / lengths[k]

# Output
print("Best Tour:", bestTour)
print("Best Distance:", bestDistance)