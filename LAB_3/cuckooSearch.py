import random

# Cuckoo Search Algorithm for Network Routing

graph = {
    'S': {'A': 4, 'B': 2, 'D': 7},
    'A': {'B': 1, 'T': 5},
    'B': {'C': 3},
    'C': {'D': 1, 'T': 2},
    'D': {'T': 6},
    'T': {}
}

# Parameters
NUM_NESTS = 5
MAX_ITERATIONS = 5
PA = 0.25

# Calculate total route cost
def route_cost(route):
    cost = 0
    for i in range(len(route) - 1):
        if route[i + 1] not in graph[route[i]]:
            return float('inf')
        cost += graph[route[i]][route[i + 1]]
    return cost

# Fitness function
def fitness(route):
    cost = route_cost(route)
    return 1 / (1 + cost) if cost != float('inf') else 0

# Generate a random route using DFS
def generate_route():
    def dfs(node, visited, path):
        if node == 'T':
            return path

        neighbors = list(graph[node].keys())
        random.shuffle(neighbors)

        for neighbor in neighbors:
            if neighbor not in visited:
                result = dfs(
                    neighbor,
                    visited | {neighbor},
                    path + [neighbor]
                )
                if result:
                    return result

        return None

    return dfs('S', {'S'}, ['S'])

# Levy flight: Generate a modified route
def levy_flight(route):
    new_route = route.copy()

    if len(new_route) > 2:
        position = random.randint(1, len(new_route) - 2)
        node = new_route[position]

        neighbors = [
            n for n in graph
            if n not in new_route[:position]
        ]

        if neighbors:
            new_route[position] = random.choice(neighbors)

    # Check whether the new route is valid
    if route_cost(new_route) == float('inf'):
        return generate_route()

    return new_route

# Initialize nests
nests = []

while len(nests) < NUM_NESTS:
    route = generate_route()
    if route and route not in nests:
        nests.append(route)

# Find initial best solution
best_route = min(nests, key=route_cost)
best_cost = route_cost(best_route)

print("Initial Nests:")
for route in nests:
    print(
        "Route:", " -> ".join(route),
        "Cost:", route_cost(route),
        "Fitness:", round(fitness(route), 4)
    )

# Cuckoo Search iterations
for iteration in range(1, MAX_ITERATIONS + 1):

    print("\nIteration:", iteration)

    # Select a random nest
    index = random.randrange(NUM_NESTS)

    # Generate new solution using Levy flight
    new_route = levy_flight(nests[index])

    new_cost = route_cost(new_route)
    old_cost = route_cost(nests[index])

    print("New Route:", " -> ".join(new_route))
    print("Levy Flight Jump: 1")

    # Accept better route
    if new_cost < old_cost:
        nests[index] = new_route
        print("Route: Accepted")
    else:
        print("Route: Rejected")

    # Abandon some nests based on discovery probability
    for i in range(NUM_NESTS):
        if random.random() < PA:
            nests[i] = generate_route()

    # Update best route
    current_best = min(nests, key=route_cost)
    current_cost = route_cost(current_best)

    if current_cost < best_cost:
        best_route = current_best.copy()
        best_cost = current_cost

    print("Abandoned Nests:", PA)
    print("Best Route:", " -> ".join(best_route))
    print("Best Cost:", best_cost)

# Final result
print("\nFinal Best Route:")
print("Route:", " -> ".join(best_route))
print("Total Cost:", best_cost)
print("Fitness:", round(1 / (1 + best_cost), 4))
