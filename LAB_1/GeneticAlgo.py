import random
import math

def fitness_function(x):
    return x * math.sin(10 * math.pi * x) + 2.0

POP_SIZE = 50
MUTATION_RATE = 0.1
CROSSOVER_RATE = 0.8
GENERATIONS = 100
LOWER_BOUND = -1.0
UPPER_BOUND = 2.0
def create_population(size, low, high):
    return [random.uniform(low, high) for _ in range(size)]

def select_parent(population, fitnesses, k=3):
    selected_indices = random.sample(range(len(population)), k)
    best_idx = max(selected_indices, key=lambda idx: fitnesses[idx])
    return population[best_idx]

def crossover(parent1, parent2, rate):
    if random.random() < rate:
        alpha = random.random()
        child1 = alpha * parent1 + (1 - alpha) * parent2
        child2 = alpha * parent2 + (1 - alpha) * parent1
        return child1, child2
    return parent1, parent2

def mutate(individual, rate, low, high):
    if random.random() < rate:
        individual += random.gauss(0, 0.2)
        individual = max(low, min(high, individual))  
    return individual

def genetic_algorithm():
    population = create_population(POP_SIZE, LOWER_BOUND, UPPER_BOUND)
    best_solution = None
    best_fitness = float('-inf')

    for gen in range(GENERATIONS):
        fitnesses = [fitness_function(ind) for ind in population]

        for ind, fit in zip(population, fitnesses):
            if fit > best_fitness:
                best_fitness = fit
                best_solution = ind
        next_population = [best_solution]
        while len(next_population) < POP_SIZE:
            p1 = select_parent(population, fitnesses)
            p2 = select_parent(population, fitnesses)
            c1, c2 = crossover(p1, p2, CROSSOVER_RATE)
            next_population.append(mutate(c1, MUTATION_RATE, LOWER_BOUND, UPPER_BOUND))
            if len(next_population) < POP_SIZE:
                next_population.append(mutate(c2, MUTATION_RATE, LOWER_BOUND, UPPER_BOUND))

        population = next_population

    print(f"Best Solution (x): {best_solution:.6f}")
    print(f"Maximum Fitness f(x): {best_fitness:.6f}")

if __name__ == "__main__":
    random.seed(42)  
    genetic_algorithm()