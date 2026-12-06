
include <stdio.h>
include <stdlib.h>
include <time.h>

define TASKS 5
define MACHINES 3
define ROWS 3
define COLS 3
define CELLS 9
define ITERATIONS 5

int timeMatrix[TASKS][MACHINES] = {
    {4, 7, 6},
    {6, 3, 5},
    {5, 8, 4},
    {7, 5, 3},
    {3, 6, 7}
};

int population[CELLS][TASKS];
int bestSchedule[TASKS];
int bestMakespan = 999;

int calculateMakespan(int schedule[]) {
    int load[MACHINES] = {0};

    for (int i = 0; i < TASKS; i++) {
        int machine = schedule[i];
        load[machine] += timeMatrix[i][machine];
    }

    int max = 0;

    for (int i = 0; i < MACHINES; i++) {
        if (load[i] > max)
            max = load[i];
    }

    return max;
}

double fitness(int makespan) {
    return 1.0 / (1 + makespan);
}

void printSchedule(int schedule[]) {
    for (int i = 0; i < TASKS; i++)
        printf("T%d->M%d ", i + 1, schedule[i] + 1);
}

void initializePopulation() {
    for (int i = 0; i < CELLS; i++) {
        for (int j = 0; j < TASKS; j++) {
            population[i][j] = rand() % MACHINES;
        }
    }
}

void findBest() {
    for (int i = 0; i < CELLS; i++) {
        int cost = calculateMakespan(population[i]);

        if (cost < bestMakespan) {
            bestMakespan = cost;

            for (int j = 0; j < TASKS; j++)
                bestSchedule[j] = population[i][j];
        }
    }
}

int getNeighbor(int cell, int direction) {
    int row = cell / COLS;
    int col = cell % COLS;

    if (direction == 0 && row > 0)
        return cell - COLS;

    if (direction == 1 && row < ROWS - 1)
        return cell + COLS;

    if (direction == 2 && col > 0)
        return cell - 1;

    if (direction == 3 && col < COLS - 1)
        return cell + 1;

    return cell;
}

void updateCells() {
    int newPopulation[CELLS][TASKS];
    int updated = 0;

    for (int i = 0; i < CELLS; i++) {

        int neighbors[4];

        for (int j = 0; j < 4; j++)
            neighbors[j] = getNeighbor(i, j);

        // Select the two best neighboring cells
        int b1 = neighbors[0];
        int b2 = neighbors[1];

        for (int j = 0; j < 4; j++) {
            if (calculateMakespan(population[neighbors[j]]) <
                calculateMakespan(population[b1])) {
                b2 = b1;
                b1 = neighbors[j];
            }
            else if (neighbors[j] != b1 &&
                calculateMakespan(population[neighbors[j]]) <
                calculateMakespan(population[b2])) {
                b2 = neighbors[j];
            }
        }

        // Crossover
        int child[TASKS];

        for (int j = 0; j < TASKS; j++) {
            child[j] = (j % 2 == 0)
                ? population[b1][j]
                : population[b2][j];
        }

        // Mutation
        if ((double)rand() / RAND_MAX < 0.35) {
            int task = rand() % TASKS;
            child[task] = rand() % MACHINES;
        }

        // State update: accept only better schedule
        if (calculateMakespan(child) <
            calculateMakespan(population[i])) {

            for (int j = 0; j < TASKS; j++)
                newPopulation[i][j] = child[j];

            updated++;
        }
        else {
            for (int j = 0; j < TASKS; j++)
                newPopulation[i][j] = population[i][j];
        }
    }

    for (int i = 0; i < CELLS; i++) {
        for (int j = 0; j < TASKS; j++)
            population[i][j] = newPopulation[i][j];
    }

    printf("Cells updated: %d\n", updated);
}

int main() {
    srand(time(NULL));

    printf("PARALLEL CELLULAR ALGORITHM\n");
    printf("Task Scheduling in Grid Computing\n\n");

    printf("Number of Tasks: %d\n", TASKS);
    printf("Number of Machines: %d\n", MACHINES);
    printf("Grid Size: %d x %d\n", ROWS, COLS);
    printf("Number of Cells: %d\n\n", CELLS);

    initializePopulation();

    printf("INITIAL POPULATION\n");

    for (int i = 0; i < CELLS; i++) {
        printf("Cell %d: ", i);

        printSchedule(population[i]);

        int cost = calculateMakespan(population[i]);

        printf(" Makespan: %d\n", cost);
    }

    findBest();

    printf("\nInitial Best Makespan: %d\n", bestMakespan);
    printf("Initial Best Fitness: %.4f\n",
           fitness(bestMakespan));

    // PCA iterations
    for (int iter = 1; iter <= ITERATIONS; iter++) {

        printf("\nITERATION %d\n", iter);

        updateCells();

        findBest();

        printf("Best Makespan: %d\n", bestMakespan);
        printf("Best Fitness: %.4f\n",
               fitness(bestMakespan));
    }

    // Final result
    printf("\n========== FINAL RESULT ==========\n");

    printf("Best Makespan: %d\n", bestMakespan);

    printf("Best Fitness: %.4f\n",
           fitness(bestMakespan));

    printf("Optimal Schedule:\n");

    printSchedule(bestSchedule);

    printf("\n\nMachine Loads:\n");

    int load[MACHINES] = {0};

    for (int i = 0; i < TASKS; i++) {
        int m = bestSchedule[i];
        load[m] += timeMatrix[i][m];
    }

    for (int i = 0; i < MACHINES; i++)
        printf("M%d: %d\n", i + 1, load[i]);

    printf("\nTotal Tasks: %d\n", TASKS);
    printf("Total Machines: %d\n", MACHINES);
    printf("Iterations: %d\n", ITERATIONS);

    return 0;
}
