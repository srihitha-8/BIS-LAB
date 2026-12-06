
import random

# Step 1: Set parameters
N = 8
POPULATION_SIZE = 4
GENERATIONS = 100
CROSSOVER_RATE = 0.8
MUTATION_RATE = 0.1

random.seed(6)


# Step 2: Calculate conflicts
def count_conflicts(chromosome):
    conflicts = 0

    for i in range(N):
        for j in range(i + 1, N):

            # Check same row or same diagonal
            if (chromosome[i] == chromosome[j] or
                abs(chromosome[i] - chromosome[j]) == abs(i - j)):

                conflicts += 1

    return conflicts


# Step 3: Fitness function
def fitness(chromosome):
    maximum_pairs = N * (N - 1) // 2

    return maximum_pairs - count_conflicts(chromosome)


# Step 4: Create initial population
def create_population():
    population = []

    for _ in range(POPULATION_SIZE):
        chromosome = [
            random.randint(0, N - 1)
            for _ in range(N)
        ]

        population.append(chromosome)

    return population


# Step 5: Tournament selection
def selection(population):
    candidates = random.sample(population, 3)

    return max(candidates, key=fitness)


# Step 6: Crossover
def crossover(parent1, parent2):

    if random.random() < CROSSOVER_RATE:

        point = random.randint(1, N - 1)

        child1 = parent1[:point] + parent2[point:]
        child2 = parent2[:point] + parent1[point:]

    else:
        child1 = parent1.copy()
        child2 = parent2.copy()

    return child1, child2


# Step 7: Mutation
def mutation(child):

    child = child.copy()

    for i in range(N):

        if random.random() < MUTATION_RATE:

            child[i] = random.randint(0, N - 1)

    return child


# Step 8: Genetic Algorithm
def genetic_algorithm():

    population = create_population()

    best = min(population, key=count_conflicts)

    print("Generation 0:")
    print("Best chromosome:", best)
    print("Best conflicts:", count_conflicts(best))

    for generation in range(1, GENERATIONS + 1):

        new_population = []

        # Elitism: preserve the best chromosome
        best = min(population, key=count_conflicts)

        new_population.append(best.copy())

        # Generate new children
        while len(new_population) < POPULATION_SIZE:

            # Selection
            parent1 = selection(population)
            parent2 = selection(population)

            # Crossover
            child1, child2 = crossover(parent1, parent2)

            # Mutation
            child1 = mutation(child1)
            child2 = mutation(child2)

            new_population.append(child1)

            if len(new_population) < POPULATION_SIZE:
                new_population.append(child2)

        population = new_population

        # Find best solution
        current_best = min(population, key=count_conflicts)

        if count_conflicts(current_best) < count_conflicts(best):
            best = current_best.copy()

        # Stop if a solution is found
        if count_conflicts(best) == 0:
            print("\nSolution found at generation:", generation)
            break

    return best


# Step 9: Display final result
solution = genetic_algorithm()

print("\n========== FINAL RESULT ==========")

print("Best Chromosome:", solution)

print("Total Conflicts:", count_conflicts(solution))

print("Fitness Value:", fitness(solution))

if count_conflicts(solution) == 0:
    print("N-Queens solution found!")

    print("\nChessboard:")

    for row in range(N):
        for col in range(N):
            if solution[col] == row:
                print(" Q ", end="")
            else:
                print(" . ", end="")
        print()

else:
    print("A conflict-free solution was not found.")
