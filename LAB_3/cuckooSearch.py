import random
import math

def objective_function(position):
    x, y = position
    return x**2 + y**2

NUM_NESTS = 25
DIMENSIONS = 2
PA = 0.25
ITERATIONS = 100
LOWER_BOUND = -10.0
UPPER_BOUND = 10.0

def levy_flight(beta=1.5):
    num = math.gamma(1 + beta) * math.sin(math.pi * beta / 2)
    den = math.gamma((1 + beta) / 2) * beta * (2 ** ((beta - 1) / 2))
    sigma_u = (num / den) ** (1 / beta)

    u = random.gauss(0, sigma_u)
    v = random.gauss(0, 1)
    step = u / (abs(v) ** (1 / beta))
    return step

def get_cuckoo_solution(nest, best_nest):
    new_nest = []
    for d in range(DIMENSIONS):
        step = levy_flight()
        step_size = 0.01 * step * (nest[d] - best_nest[d])
        val = nest[d] + step_size * random.gauss(0, 1)
        val = max(LOWER_BOUND, min(UPPER_BOUND, val))
        new_nest.append(val)
    return new_nest

def abandon_worst_nests(nests, fitnesses, pa):
    n = len(nests)
    num_abandon = int(pa * n)
    sorted_indices = sorted(range(n), key=lambda i: fitnesses[i], reverse=True)

    for idx in sorted_indices[:num_abandon]:
        i, j = random.sample(range(n), 2)
        step_size = random.random()
        new_nest = []
        for d in range(DIMENSIONS):
            val = nests[idx][d] + step_size * (nests[i][d] - nests[j][d])
            val = max(LOWER_BOUND, min(UPPER_BOUND, val))
            new_nest.append(val)
        nests[idx] = new_nest
        fitnesses[idx] = objective_function(new_nest)

def cuckoo_search():
    nests = [
        [random.uniform(LOWER_BOUND, UPPER_BOUND) for _ in range(DIMENSIONS)]
        for _ in range(NUM_NESTS)
    ]
    fitnesses = [objective_function(nest) for nest in nests]

    best_idx = min(range(NUM_NESTS), key=lambda i: fitnesses[i])
    best_nest = list(nests[best_idx])
    best_fitness = fitnesses[best_idx]

    for iteration in range(ITERATIONS):
        i = random.randint(0, NUM_NESTS - 1)
        new_nest = get_cuckoo_solution(nests[i], best_nest)
        new_fitness = objective_function(new_nest)

        j = random.randint(0, NUM_NESTS - 1)
        if new_fitness < fitnesses[j]:
            nests[j] = new_nest
            fitnesses[j] = new_fitness

        abandon_worst_nests(nests, fitnesses, PA)

        current_best_idx = min(range(NUM_NESTS), key=lambda k: fitnesses[k])
        if fitnesses[current_best_idx] < best_fitness:
            best_fitness = fitnesses[current_best_idx]
            best_nest = list(nests[current_best_idx])

    print(f"Best Nest Position (x, y): ({best_nest[0]:.6f}, {best_nest[1]:.6f})")
    print(f"Minimum Fitness f(x, y): {best_fitness:.6e}")

if __name__ == "__main__":
    random.seed(42)
    cuckoo_search()