import random

def objective_function(position):
    x, y = position
    return x**2 + y**2

NUM_WOLVES = 30
DIMENSIONS = 2
ITERATIONS = 100
LOWER_BOUND = -10.0
UPPER_BOUND = 10.0

def grey_wolf_optimizer():
    wolves = [
        [random.uniform(LOWER_BOUND, UPPER_BOUND) for _ in range(DIMENSIONS)]
        for _ in range(NUM_WOLVES)
    ]

    alpha_pos = [0.0] * DIMENSIONS
    alpha_score = float('inf')

    beta_pos = [0.0] * DIMENSIONS
    beta_score = float('inf')

    delta_pos = [0.0] * DIMENSIONS
    delta_score = float('inf')

    for iteration in range(ITERATIONS):
        for i in range(NUM_WOLVES):
            fitness = objective_function(wolves[i])

            if fitness < alpha_score:
                delta_score = beta_score
                delta_pos = list(beta_pos)
                beta_score = alpha_score
                beta_pos = list(alpha_pos)
                alpha_score = fitness
                alpha_pos = list(wolves[i])
            elif fitness < beta_score:
                delta_score = beta_score
                delta_pos = list(beta_pos)
                beta_score = fitness
                beta_pos = list(wolves[i])
            elif fitness < delta_score:
                delta_score = fitness
                delta_pos = list(wolves[i])

        a = 2.0 - iteration * (2.0 / ITERATIONS)

        for i in range(NUM_WOLVES):
            for d in range(DIMENSIONS):
                r1, r2 = random.random(), random.random()
                A1 = 2.0 * a * r1 - a
                C1 = 2.0 * r2
                D_alpha = abs(C1 * alpha_pos[d] - wolves[i][d])
                X1 = alpha_pos[d] - A1 * D_alpha

                r1, r2 = random.random(), random.random()
                A2 = 2.0 * a * r1 - a
                C2 = 2.0 * r2
                D_beta = abs(C2 * beta_pos[d] - wolves[i][d])
                X2 = beta_pos[d] - A2 * D_beta

                r1, r2 = random.random(), random.random()
                A3 = 2.0 * a * r1 - a
                C3 = 2.0 * r2
                D_delta = abs(C3 * delta_pos[d] - wolves[i][d])
                X3 = delta_pos[d] - A3 * D_delta

                new_val = (X1 + X2 + X3) / 3.0
                wolves[i][d] = max(LOWER_BOUND, min(UPPER_BOUND, new_val))

    print(f"Best Alpha Wolf Position (x, y): ({alpha_pos[0]:.6f}, {alpha_pos[1]:.6f})")
    print(f"Minimum Fitness f(x, y): {alpha_score:.6e}")

if __name__ == "__main__":
    random.seed(42)
    grey_wolf_optimizer()