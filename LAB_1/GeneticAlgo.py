
import random

# Step 1: Set parameters
N = 8
POPULATION_SIZE = 4
GENERATIONS = 100
CROSSOVER_RATE = 0.8
MUTATION_RATE = 0.1

random.seed(6)


# Step 2: Calculate the number of conflicts
def count_conflicts(chromosome):
    conflicts = 0

    for i in range(N):
        for j in range(i + 1, N):

            # Same row OR same diagonal
            if (chromosome[i] == chromosome[j] or
                abs(chromosome[i] - chromosome[j]) == abs(i - j)):

                conflicts += 1

    return conflicts


# Step 3: Fitness function
# Higher fitness means fewer conflicts
def fitness(chromosome):
    maximum_pairs = N * (N - 1) // 2
    return maximum_pairs - count_conflicts(chromosome)


# Step 4: Create initial population
def create_population():
    population = []

    for _ in range(POPULATION_SIZE):
        chromosome = [random.randint(0, N - 1)
                      for _ in range(N)]
        population.append(chromosome)

    return population


# Step 5: Selection using tournament selection
def selection(population):
    candidates = random.sample(population, 3)

    # Select the individual with the highest fitness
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

    for i in range(N):

        if random.random() < MUTATION_RATE:

            # Change the queen's row position
            child[i] = random.randint(0, N - 1)

    return child


# Step 8: Genetic Algorithm
def genetic_algorithm():

    population = create_population()

    # Find the initial best individual
    best = min(population, key=count_conflicts)

    print("Generation 0:")
    print("Best chromosome:", best)
    print("Best conflicts:", count_conflicts(best))

    # Repeat for each generation
    for generation in range(1, GENERATIONS + 1):

        new_population = []

        # Preserve the best individual (elitism)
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

        # Replace old population
        population = new_population

        # Find the best chromosome
        current_best = min(population, key=count_conflicts)

        if count_conflicts(current_best) < count_conflicts(best):
            best = current_best.copy()

        # Display progress
        if generation == GENERATIONS:
            print("\nGeneration", generation)
            print("Best chromosome:", current_best)
            print("Best conflicts:", count_conflicts(current_best))

    return current_best


# Step 9: Display final result
solution = genetic_algorithm()

print("\nFinal Solution:")
print("Chromosome:", solution)
print("Total conflicts:", count_conflicts(solution))

if count_conflicts(solution) == 0:
    print("N-Queens solution found!")
else:
    print("A conflict-free solution was not found.")
