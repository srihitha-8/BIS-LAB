import random

def objective_function(position):
    x, y = position
    return x**2 + y**2

GRID_ROWS = 5
GRID_COLS = 5
DIMENSIONS = 2
ITERATIONS = 100
LOWER_BOUND = -10.0
UPPER_BOUND = 10.0
MUTATION_SCALE = 0.2

def get_moore_neighbors(r, c, rows, cols):
    neighbors = []
    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            if dr == 0 and dc == 0:
                continue
            nr = (r + dr) % rows
            nc = (c + dc) % cols
            neighbors.append((nr, nc))
    return neighbors

def parallel_cellular_algorithm():
    grid = [
        [
            [random.uniform(LOWER_BOUND, UPPER_BOUND) for _ in range(DIMENSIONS)]
            for _ in range(GRID_COLS)
        ]
        for _ in range(GRID_ROWS)
    ]

    best_position = None
    best_fitness = float('inf')

    for iteration in range(ITERATIONS):
        fitness_grid = [
            [objective_function(grid[r][c]) for c in range(GRID_COLS)]
            for r in range(GRID_ROWS)
        ]

        for r in range(GRID_ROWS):
            for c in range(GRID_COLS):
                if fitness_grid[r][c] < best_fitness:
                    best_fitness = fitness_grid[r][c]
                    best_position = list(grid[r][c])

        next_grid = [[None] * GRID_COLS for _ in range(GRID_ROWS)]

        for r in range(GRID_ROWS):
            for c in range(GRID_COLS):
                neighbors = get_moore_neighbors(r, c, GRID_ROWS, GRID_COLS)
                best_neighbor_r, best_neighbor_c = min(
                    neighbors, key=lambda pos: fitness_grid[pos[0]][pos[1]]
                )

                if fitness_grid[best_neighbor_r][best_neighbor_c] < fitness_grid[r][c]:
                    leader = grid[best_neighbor_r][best_neighbor_c]
                    current = grid[r][c]
                    new_cell = []
                    for d in range(DIMENSIONS):
                        alpha = random.random()
                        val = current[d] + alpha * (leader[d] - current[d]) + random.gauss(0, MUTATION_SCALE * (1 - iteration / ITERATIONS))
                        val = max(LOWER_BOUND, min(UPPER_BOUND, val))
                        new_cell.append(val)
                    next_grid[r][c] = new_cell
                else:
                    new_cell = []
                    for d in range(DIMENSIONS):
                        val = grid[r][c][d] + random.gauss(0, MUTATION_SCALE * (1 - iteration / ITERATIONS))
                        val = max(LOWER_BOUND, min(UPPER_BOUND, val))
                        new_cell.append(val)
                    next_grid[r][c] = new_cell

        grid = next_grid

    print(f"Best Cell Position (x, y): ({best_position[0]:.6f}, {best_position[1]:.6f})")
    print(f"Minimum Fitness f(x, y): {best_fitness:.6e}")

if __name__ == "__main__":
    random.seed(42)
    parallel_cellular_algorithm()