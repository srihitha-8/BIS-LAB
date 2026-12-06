import random
import math

def objective_function(x):
    return x * math.sin(10 * math.pi * x) + 2.0

POP_SIZE = 50
NUM_GENES = 16
MUTATION_RATE = 0.05
CROSSOVER_RATE = 0.8
GENERATIONS = 100
LOWER_BOUND = -1.0
UPPER_BOUND = 2.0

def express_gene(chromosome, low, high):
    binary_str = "".join(str(bit) for bit in chromosome)
    decimal_val = int(binary_str, 2)
    max_val = (2 ** len(chromosome)) - 1
    return low + (decimal_val / max_val) * (high - low)

def create_population(pop_size, num_genes):
    return [
        [random.randint(0, 1) for _ in range(num_genes)]
        for _ in range(pop_size)
    ]

def select_parent(population, fitnesses, k=3):
    selected = random.sample(range(len(population)), k)
    best_idx = max(selected, key=lambda idx: fitnesses[idx])
    return list(population[best_idx])

def crossover(parent1, parent2, rate):
    if random.random() < rate:
        point = random.randint(1, len(parent1) - 1)
        child1 = parent1[:point] + parent2[point:]
        child2 = parent2[:point] + parent1[point:]
        return child1, child2
    return list(parent1), list(parent2)

def mutate(chromosome, rate):
    for i in range(len(chromosome)):
        if random.random() < rate:
            chromosome[i] = 1 - chromosome[i]
    return chromosome

def gene_expression_algorithm():
    population = create_population(POP_SIZE, NUM_GENES)
    best_chromosome = None
    best_solution = None
    best_fitness = float('-inf')

    for gen in range(GENERATIONS):
        expressed_solutions = [
            express_gene(chrom, LOWER_BOUND, UPPER_BOUND)
            for chrom in population
        ]
        fitnesses = [objective_function(x) for x in expressed_solutions]

        for chrom, sol, fit in zip(population, expressed_solutions, fitnesses):
            if fit > best_fitness:
                best_fitness = fit
                best_solution = sol
                best_chromosome = list(chrom)

        next_population = [list(best_chromosome)]
        while len(next_population) < POP_SIZE:
            p1 = select_parent(population, fitnesses)
            p2 = select_parent(population, fitnesses)
            c1, c2 = crossover(p1, p2, CROSSOVER_RATE)
            next_population.append(mutate(c1, MUTATION_RATE))
            if len(next_population) < POP_SIZE:
                next_population.append(mutate(c2, MUTATION_RATE))

        population = next_population

    print(f"Best Genetic Sequence: {''.join(map(str, best_chromosome))}")
    print(f"Expressed Solution (x): {best_solution:.6f}")
    print(f"Maximum Fitness f(x): {best_fitness:.6f}")

if __name__ == "__main__":
    random.seed(42)
    gene_expression_algorithm()