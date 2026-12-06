import random
from collections import deque

# Grey Wolf Optimizer (GWO) for Robot Path Optimization

# Grid parameters
SIZE = 8
START = (0, 0)
DESTINATION = (7, 7)

OBSTACLES = {
    (2, 2), (2, 3), (3, 3),
    (4, 4), (5, 4), (5, 5)
}

# GWO parameters
NUM_WOLVES = 5
MAX_ITERATIONS = 5
NUM_WAYPOINTS = 5
PENALTY = 100


# Check valid grid position
def is_valid(pos):
    x, y = pos
    return (
        0 <= x < SIZE and
        0 <= y < SIZE and
        pos not in OBSTACLES
    )


# Find nearest valid position
def nearest_valid(pos):
    x, y = pos
    x = max(0, min(SIZE - 1, x))
    y = max(0, min(SIZE - 1, y))

    if is_valid((x, y)):
        return (x, y)

    for radius in range(1, SIZE):
        for i in range(SIZE):
            for j in range(SIZE):
                if abs(i - x) + abs(j - y) == radius:
                    if is_valid((i, j)):
                        return (i, j)

    return START


# BFS to connect two waypoints
def bfs(source, target):
    queue = deque([[source]])
    visited = {source}

    while queue:
        path = queue.popleft()
        current = path[-1]

        if current == target:
            return path

        x, y = current

        neighbors = [
            (x + 1, y),
            (x - 1, y),
            (x, y + 1),
            (x, y - 1)
        ]

        for neighbor in neighbors:
            if is_valid(neighbor) and neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])

    return []


# Generate a complete path using BFS
def create_path(waypoints):
    points = [START]

    for wp in waypoints:
        points.append(nearest_valid(wp))

    points.append(DESTINATION)

    complete_path = []

    for i in range(len(points) - 1):
        segment = bfs(points[i], points[i + 1])

        if not segment:
            return []

        if complete_path:
            complete_path.extend(segment[1:])
        else:
            complete_path.extend(segment)

    return complete_path


# Fitness function
def fitness(path):
    if not path:
        return float('inf')

    length = len(path) - 1

    collisions = sum(
        1 for point in path if point in OBSTACLES
    )

    return length + PENALTY * collisions


# Generate random wolf
def generate_wolf():
    return [
        (
            random.randint(0, SIZE - 1),
            random.randint(0, SIZE - 1)
        )
        for _ in range(NUM_WAYPOINTS)
    ]


# Calculate GWO coefficients
def calculate_coefficients(iteration):
    a = 2 - (2 * iteration / MAX_ITERATIONS)
    return a


# Update wolf position using Alpha, Beta and Delta
def update_wolf(wolf, alpha, beta, delta, a):

    new_wolf = []

    for i in range(NUM_WAYPOINTS):

        updated_coordinates = []

        for d in range(2):

            x = wolf[i][d]

            r1, r2 = random.random(), random.random()
            A1 = 2 * a * r1 - a
            C1 = 2 * r2
            D_alpha = abs(C1 * alpha[i][d] - x)
            X1 = alpha[i][d] - A1 * D_alpha

            r1, r2 = random.random(), random.random()
            A2 = 2 * a * r1 - a
            C2 = 2 * r2
            D_beta = abs(C2 * beta[i][d] - x)
            X2 = beta[i][d] - A2 * D_beta

            r1, r2 = random.random(), random.random()
            A3 = 2 * a * r1 - a
            C3 = 2 * r2
            D_delta = abs(C3 * delta[i][d] - x)
            X3 = delta[i][d] - A3 * D_delta

            new_position = (X1 + X2 + X3) / 3

            updated_coordinates.append(
                max(0, min(SIZE - 1, round(new_position)))
            )

        new_wolf.append(tuple(updated_coordinates))

    return new_wolf


# Initialize wolf population
wolves = [generate_wolf() for _ in range(NUM_WOLVES)]

# Initial fitness calculation
wolves.sort(
    key=lambda wolf: fitness(create_path(wolf))
)

alpha = wolves[0].copy()
beta = wolves[1].copy()
delta = wolves[2].copy()

print("Starting Point:", START)
print("Destination:", DESTINATION)
print("Number of Wolves:", NUM_WOLVES)
print("Number of Iterations:", MAX_ITERATIONS)

print("\nInitial Population")

print("Alpha Fitness:", fitness(create_path(alpha)))
print("Beta Fitness:", fitness(create_path(beta)))
print("Delta Fitness:", fitness(create_path(delta)))


# Grey Wolf Optimization
for iteration in range(1, MAX_ITERATIONS + 1):

    a = calculate_coefficients(iteration)

    new_wolves = []

    for wolf in wolves:

        updated_wolf = update_wolf(
            wolf, alpha, beta, delta, a
        )

        new_wolves.append(updated_wolf)

    wolves = new_wolves

    # Evaluate fitness
    wolves.sort(
        key=lambda wolf: fitness(create_path(wolf))
    )

    alpha = wolves[0].copy()
    beta = wolves[1].copy()
    delta = wolves[2].copy()

    alpha_fitness = fitness(create_path(alpha))
    beta_fitness = fitness(create_path(beta))
    delta_fitness = fitness(create_path(delta))

    print("\nIteration:", iteration)
    print("Alpha Fitness:", alpha_fitness)
    print("Beta Fitness:", beta_fitness)
    print("Delta Fitness:", delta_fitness)


# Final Result
best_path = create_path(alpha)
best_fitness = fitness(best_path)

print("\n---------- FINAL RESULT ----------")

print("Best Wolf: Alpha")
print("Best Fitness:", best_fitness)
print("Total Path Length:", len(best_path) - 1, "moves")

print("Obstacles:", sum(
    1 for point in best_path if point in OBSTACLES
))

print("\nBest Path:")

print(" -> ".join(str(point) for point in best_path))
