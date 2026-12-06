import random
import math

CITIES = [
    (0, 0),
    (1, 5),
    (4, 2),
    (6, 6),
    (8, 3),
    (5, 0)
]

NUM_CITIES = len(CITIES)
NUM_ANTS = 10
ALPHA = 1.0
BETA = 2.0
RHO = 0.5
INITIAL_PHEROMONE = 1.0
Q = 100.0
ITERATIONS = 100

def calculate_distance(city1, city2):
    return math.hypot(city1[0] - city2[0], city1[1] - city2[1])

def build_distance_matrix(cities):
    n = len(cities)
    matrix = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i != j:
                matrix[i][j] = calculate_distance(cities[i], cities[j])
    return matrix

def tour_length(tour, dist_matrix):
    total = 0.0
    for i in range(len(tour)):
        from_city = tour[i]
        to_city = tour[(i + 1) % len(tour)]
        total += dist_matrix[from_city][to_city]
    return total

def select_next_city(current_city, unvisited, pheromones, dist_matrix):
    probabilities = []
    total_weight = 0.0

    for city in unvisited:
        tau = pheromones[current_city][city] ** ALPHA
        eta = (1.0 / dist_matrix[current_city][city]) ** BETA
        weight = tau * eta
        probabilities.append((city, weight))
        total_weight += weight

    r = random.uniform(0, total_weight)
    cumulative = 0.0
    for city, weight in probabilities:
        cumulative += weight
        if r <= cumulative:
            return city
    return probabilities[-1][0]

def ant_colony_optimization():
    dist_matrix = build_distance_matrix(CITIES)
    pheromones = [[INITIAL_PHEROMONE] * NUM_CITIES for _ in range(NUM_CITIES)]

    best_tour = None
    best_distance = float('inf')

    for iteration in range(ITERATIONS):
        all_tours = []

        for ant in range(NUM_ANTS):
            start_city = random.randint(0, NUM_CITIES - 1)
            tour = [start_city]
            unvisited = set(range(NUM_CITIES)) - {start_city}

            while unvisited:
                next_city = select_next_city(tour[-1], unvisited, pheromones, dist_matrix)
                tour.append(next_city)
                unvisited.remove(next_city)

            length = tour_length(tour, dist_matrix)
            all_tours.append((tour, length))

            if length < best_distance:
                best_distance = length
                best_tour = tour

        for i in range(NUM_CITIES):
            for j in range(NUM_CITIES):
                pheromones[i][j] *= (1.0 - RHO)

        for tour, length in all_tours:
            deposit = Q / length
            for i in range(NUM_CITIES):
                u = tour[i]
                v = tour[(i + 1) % NUM_CITIES]
                pheromones[u][v] += deposit
                pheromones[v][u] += deposit

    route_display = best_tour + [best_tour[0]]
    print(f"Best Route (City Indices): {route_display}")
    print(f"Shortest Distance: {best_distance:.4f}")

if __name__ == "__main__":
    random.seed(42)
    ant_colony_optimization()