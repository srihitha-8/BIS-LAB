
import random
import math

# Step 1: Initialize parameters
NUM_PARTICLES = 10
ITERATIONS = 30

W = 0.5
C1 = 1.5
C2 = 1.5

MIN_ANGLE = 0
MAX_ANGLE = 60

random.seed(42)

# Step 2: Define the fitness function
def fitness(beta):

    beta = math.radians(beta)

    energy = (
        5.2 * math.cos(beta - math.radians(18))
        + 0.8 * math.cos(beta - math.radians(35))
        + 0.3 * math.cos(beta - math.radians(50))
    )

    return energy


# Step 3: Create initial particles
# Initial positions taken from your notebook

positions = [
    38.37, 1.5, 16.5, 13.39, 44.19,
    40.6, 52.53, 5.22, 25.32, 17.9
]

# Assign random velocities
velocities = [
    random.uniform(-2, 2)
    for _ in range(NUM_PARTICLES)
]

# Step 4: Initialize personal best
pbest = positions.copy()

pbest_fitness = [
    fitness(position) for position in positions
]

# Step 5: Find global best
gbest_index = pbest_fitness.index(max(pbest_fitness))

gbest = pbest[gbest_index]
gbest_fitness = pbest_fitness[gbest_index]


# Display initial particles
print("Initial Particles:")

for i in range(NUM_PARTICLES):
    print(
        f"P{i+1}: Angle = {positions[i]:.2f} "
        f"Energy = {fitness(positions[i]):.4f}"
    )

print("\nInitial Global Best:")
print("Best Angle:", round(gbest, 4))
print("Best Energy:", round(gbest_fitness, 4))


# Step 6: Repeat for each iteration
for iteration in range(1, ITERATIONS + 1):

    for i in range(NUM_PARTICLES):

        r1 = random.random()
        r2 = random.random()

        # Update velocity
        velocities[i] = (
            W * velocities[i]
            + C1 * r1 * (pbest[i] - positions[i])
            + C2 * r2 * (gbest - positions[i])
        )

        # Update position
        positions[i] += velocities[i]

        # Keep angle within allowed range
        positions[i] = max(
            MIN_ANGLE,
            min(MAX_ANGLE, positions[i])
        )

        # Calculate new fitness
        current_fitness = fitness(positions[i])

        # Update personal best
        if current_fitness > pbest_fitness[i]:

            pbest[i] = positions[i]
            pbest_fitness[i] = current_fitness

        # Update global best
        if current_fitness > gbest_fitness:

            gbest = positions[i]
            gbest_fitness = current_fitness

    # Display progress every 5 iterations
    if iteration % 5 == 0:

        print("\nIteration:", iteration)
        print("Best Angle:", round(gbest, 4))
        print("Best Energy:", round(gbest_fitness, 4))


# Step 7: Display final result
print("\nFinal Result:")
print("Optimal Tilt Angle:", round(gbest, 4), "degrees")
print("Maximum Energy:", round(gbest_fitness, 4))
