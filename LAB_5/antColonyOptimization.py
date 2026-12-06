
import random
import math

# Step 1: Initialize parameters
NUM_ANTS = 10
ALPHA = 1
BETA = 2
EVAPORATION_RATE = 0.5
INITIAL_PHEROMONE = 1.0
Q = 100
ITERATIONS = 5

random.seed(42)

# Step 2: Define data points
# Each point represents a transaction or data record

data_points = {
    'P1': (4, 0),
    'P2': (8, 0),
    'P3': (2, 0),
    'P4': (7, 0),
    'P5': (0, 4)
}

# Normal cluster center
center = (0, 0)

# Step 3: Calculate Euclidean distance
def distance(point, center):

    return math.sqrt(
        (point[0] - center[0]) ** 2 +
        (point[1] - center[1]) ** 2
    )


# Step 4: Calculate anomaly score
def anomaly_score(point):

    return distance(point, center)


# Step 5: Define fitness function
def fitness(total_score):

    return 1 / (1 + total_score)


# Step 6: Initialize pheromone values
pheromone = {
    name: INITIAL_PHEROMONE
    for name in data_points
}

# Calculate heuristic values
heuristic = {
    name: 1 / (1 + anomaly_score(point))
    for name, point in data_points.items()
}


# Step 7: Select data points using ACO
def select_points():

    available = list(data_points.keys())
    selected = []

    for _ in range(2):

        probabilities = []

        for point in available:

            value = (
                (pheromone[point] ** ALPHA) *
                (heuristic[point] ** BETA)
            )

            probabilities.append(value)

        total = sum(probabilities)

        probabilities = [
            p / total for p in probabilities
        ]

        chosen = random.choices(
            available,
            weights=probabilities,
            k=1
        )[0]

        selected.append(chosen)
        available.remove(chosen)

    return selected


# Step 8: Initialize best solution
best_solution = None
best_score = float('inf')
best_fitness = 0


# Step 9: Repeat for each iteration
for iteration in range(1, ITERATIONS + 1):

    iteration_best = None
    iteration_score = float('inf')

    # Each ant explores a possible solution
    for ant in range(NUM_ANTS):

        selected = select_points()

        # Calculate total anomaly score
        total_score = sum(
            anomaly_score(data_points[p])
            for p in selected
        )

        current_fitness = fitness(total_score)

        # Find best solution in this iteration
        if total_score < iteration_score:

            iteration_score = total_score
            iteration_best = selected.copy()

        # Update global best solution
        if total_score < best_score:

            best_score = total_score
            best_solution = selected.copy()
            best_fitness = current_fitness

    # Step 10: Evaporate pheromones
    for point in pheromone:

        pheromone[point] *= (1 - EVAPORATION_RATE)

    # Step 11: Deposit new pheromone
    for point in iteration_best:

        pheromone[point] += Q / (1 + iteration_score)

    # Display iteration results
    print("\nIteration:", iteration)
    print("Selected points:", iteration_best)
    print("Total anomaly score:", round(iteration_score, 4))
    print("Fitness:", round(fitness(iteration_score), 5))


# Step 12: Display final result
print("\nFinal Result:")
print("Best selected points:", best_solution)
print("Total anomaly score:", round(best_score, 4))
print("Best fitness:", round(best_fitness, 5))
