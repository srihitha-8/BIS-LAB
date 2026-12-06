import random

def objective_function(position):
    x, y = position
    return x**2 + y**2

NUM_PARTICLES = 30
DIMENSIONS = 2
INERTIA_WEIGHT = 0.5
COGNITIVE_COEFF = 1.5
SOCIAL_COEFF = 1.5
ITERATIONS = 100
LOWER_BOUND = -10.0
UPPER_BOUND = 10.0

def particle_swarm_optimization():
    positions = [
        [random.uniform(LOWER_BOUND, UPPER_BOUND) for _ in range(DIMENSIONS)]
        for _ in range(NUM_PARTICLES)
    ]
    velocities = [
        [random.uniform(-1.0, 1.0) for _ in range(DIMENSIONS)]
        for _ in range(NUM_PARTICLES)
    ]

    pbest_positions = [list(pos) for pos in positions]
    pbest_scores = [objective_function(pos) for pos in positions]

    gbest_idx = min(range(NUM_PARTICLES), key=lambda i: pbest_scores[i])
    gbest_position = list(pbest_positions[gbest_idx])
    gbest_score = pbest_scores[gbest_idx]

    for iteration in range(ITERATIONS):
        for i in range(NUM_PARTICLES):
            fitness = objective_function(positions[i])

            if fitness < pbest_scores[i]:
                pbest_scores[i] = fitness
                pbest_positions[i] = list(positions[i])

                if fitness < gbest_score:
                    gbest_score = fitness
                    gbest_position = list(positions[i])

            for d in range(DIMENSIONS):
                r1 = random.random()
                r2 = random.random()

                cognitive_velocity = COGNITIVE_COEFF * r1 * (pbest_positions[i][d] - positions[i][d])
                social_velocity = SOCIAL_COEFF * r2 * (gbest_position[d] - positions[i][d])

                velocities[i][d] = (
                    INERTIA_WEIGHT * velocities[i][d]
                    + cognitive_velocity
                    + social_velocity
                )
                positions[i][d] += velocities[i][d]
                positions[i][d] = max(LOWER_BOUND, min(UPPER_BOUND, positions[i][d]))

    print(f"Best Position (x, y): ({gbest_position[0]:.6f}, {gbest_position[1]:.6f})")
    print(f"Minimum Fitness f(x, y): {gbest_score:.6e}")

if __name__ == "__main__":
    random.seed(42)
    particle_swarm_optimization()