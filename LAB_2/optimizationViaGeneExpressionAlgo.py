import random

# Gene Expression Algorithm - Maximum Clique Problem

# ---------------- GRAPH DEFINITION ----------------

N = 5

# Adjacency matrix
graph = [
    [0, 1, 1, 0, 0],
    [1, 0, 0, 1, 0],
    [1, 0, 0, 1, 1],
    [0, 1, 1, 0, 1],
    [0, 0, 1, 1, 0]
]

# ---------------- PARAMETERS ----------------

POPULATION_SIZE = 4
GENERATIONS = 5
MUTATION_RATE = 0.25
PENALTY = 10

# Initial population from lab record
population = [
    [1, 0, 1, 0, 0],
    [0, 1, 0, 1, 0],
    [1, 1, 0, 0, 0],
    [0, 0, 1, 1, 1]
]


# ---------------- GENE EXPRESSION ----------------

def gene_expression(chromosome):
    return [i for i in range(N) if chromosome[i] == 1]


# ---------------- FITNESS FUNCTION ----------------

def fitness(chromosome):
    vertices = gene_expression(chromosome)

    selected_vertices = len(vertices)
    missing_edges = 0

    for i in range(len(vertices)):
        for j in range(i + 1, len(vertices)):
            u = vertices[i]
            v = vertices[j]

            if graph[u][v] == 0:
                missing_edges += 1

    score = selected_vertices - (PENALTY * missing_edges)

    return score


# ---------------- DISPLAY POPULATION ----------------

def display_population(population):
    for i, chromosome in enumerate(population):
        print(
            f"Chromosome {i}: {chromosome} "
            f"Fitness Score: {fitness(chromosome)}"
        )


# ---------------- SELECTION ----------------

def selection(population):
    sorted_population = sorted(
        population,
        key=fitness,
        reverse=True
    )

    return sorted_population[:2]


# ---------------- CROSSOVER ----------------

def crossover(parent1, parent2):
    point = random.randint(1, N - 1)

    child1 = parent1[:point] + parent2[point:]
    child2 = parent2[:point] + parent1[point:]

    return child1, child2, point


# ---------------- MUTATION ----------------

def mutation(chromosome):
    chromosome = chromosome.copy()

    for i in range(N):
        if random.random() < MUTATION_RATE:
            chromosome[i] = 1 - chromosome[i]

    return chromosome


# ---------------- MAIN ALGORITHM ----------------

print("GENE EXPRESSION ALGORITHM")
print("APPLICATION: MAXIMUM CLIQUE PROBLEM")

print("\nInitial Population:")
display_population(population)

best_chromosome = max(population, key=fitness)
best_fitness = fitness(best_chromosome)

print("\nInitial Best Fitness:", best_fitness)

for generation in range(1, GENERATIONS + 1):

    print(f"\n========== GENERATION {generation} ==========")

    # Selection
    parents = selection(population)

    print("\nSelected Parents:")
    print("Parent A:", parents[0])
    print("Parent B:", parents[1])

    # Crossover
    child1, child2, point = crossover(
        parents[0], parents[1]
    )

    print("\nCrossover Point:", point)
    print("Child 1:", child1)
    print("Child 2:", child2)

    # Mutation
    child1 = mutation(child1)
    child2 = mutation(child2)

    print("\nAfter Mutation:")
    print("Child 1:", child1)
    print("Child 2:", child2)

    # Create new population
    new_population = [
        best_chromosome.copy(),
        parents[0].copy(),
        child1,
        child2
    ]

    population = new_population

    # Fitness evaluation
    print("\nPopulation After Update:")
    display_population(population)

    # Update best solution
    current_best = max(population, key=fitness)

    if fitness(current_best) > best_fitness:
        best_chromosome = current_best.copy()
        best_fitness = fitness(best_chromosome)

    print("\nBest Fitness:", best_fitness)


# ---------------- FINAL RESULT ----------------

best_vertices = gene_expression(best_chromosome)

print("\n========== FINAL BEST SOLUTION ==========")

print("Optimal Binary Gene Sequence:", best_chromosome)

print("Final Decoded Graph Vertices:", best_vertices)

print("Maximum Clique Size:", len(best_vertices))

print("Fitness Value:", fitness(best_chromosome))

print("\nSelected Vertices:")
print(best_vertices)

print("\nFinal Clique Verification:")

is_clique = True

for i in range(len(best_vertices)):
    for j in range(i + 1, len(best_vertices)):
        u = best_vertices[i]
        v = best_vertices[j]

        if graph[u][v] == 0:
            is_clique = False

if is_clique:
    print("All selected vertices are interconnected.")
    print("Valid Maximum Clique Found!")
else:
    print("Selected vertices do not form a clique.")
