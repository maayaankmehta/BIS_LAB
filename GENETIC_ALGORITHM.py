import numpy as np

WAREHOUSES = np.array([
    [10, 20],
    [30, 80],
    [70, 20],
    [80, 90],
    [50, 50]
])

STORES = np.array([
    [15, 25], [25, 75], [75, 15], [85, 85], [45, 55],
    [10, 80], [90, 20], [55, 45], [30, 30], [70, 70]
])

OPENING_COSTS = np.array([100, 120, 110, 130, 90])
TRANSPORT_COST_PER_KM = 2.0
MAX_WAREHOUSES = 3
NUM_WAREHOUSES = len(WAREHOUSES)
NUM_STORES = len(STORES)

DIST_MATRIX = np.zeros((NUM_STORES, NUM_WAREHOUSES))
for i in range(NUM_STORES):
    for j in range(NUM_WAREHOUSES):
        DIST_MATRIX[i, j] = np.linalg.norm(STORES[i] - WAREHOUSES[j])

POP_SIZE = 30
GENERATIONS = 50
CROSSOVER_RATE = 0.8
MUTATION_RATE = 0.1

def calculate_fitness(population):
    fitness_scores = []

    for ind in population:
        open_indices = np.where(ind == 1)[0]

        if len(open_indices) == 0:
            fitness_scores.append(0)
            continue

        penalty = 0
        if len(open_indices) > MAX_WAREHOUSES:
            penalty = (len(open_indices) - MAX_WAREHOUSES) * 1000

        total_opening_cost = np.sum(OPENING_COSTS[open_indices])

        total_shipping_cost = 0
        for s in range(NUM_STORES):
            min_dist = np.min(DIST_MATRIX[s, open_indices])
            total_shipping_cost += min_dist * TRANSPORT_COST_PER_KM

        total_cost = total_opening_cost + total_shipping_cost + penalty
        fitness_scores.append(1.0 / total_cost)

    return np.array(fitness_scores)

def selection(population, fitness_scores):
    selected = []
    for _ in range(len(population)):
        idx1, idx2 = np.random.choice(len(population), size=2, replace=False)
        winner = idx1 if fitness_scores[idx1] > fitness_scores[idx2] else idx2
        selected.append(population[winner].copy())
    return np.array(selected)

def crossover(parent1, parent2):
    if np.random.rand() < CROSSOVER_RATE:
        pt = np.random.randint(1, NUM_WAREHOUSES)
        c1 = np.concatenate((parent1[:pt], parent2[pt:]))
        c2 = np.concatenate((parent2[:pt], parent1[pt:]))
        return c1, c2
    return parent1.copy(), parent2.copy()

def mutation(individual):
    for i in range(NUM_WAREHOUSES):
        if np.random.rand() < MUTATION_RATE:
            individual[i] = 1 - individual[i]
    return individual

def run_facility_location_ga():
    population = np.random.randint(0, 2, size=(POP_SIZE, NUM_WAREHOUSES))

    best_overall_ind = None
    best_overall_cost = float('inf')

    for gen in range(GENERATIONS):
        fitness_scores = calculate_fitness(population)

        gen_best_idx = np.argmax(fitness_scores)
        gen_best_cost = 1.0 / fitness_scores[gen_best_idx] if fitness_scores[gen_best_idx] > 0 else float('inf')

        if gen_best_cost < best_overall_cost:
            best_overall_cost = gen_best_cost
            best_overall_ind = population[gen_best_idx].copy()

        selected = selection(population, fitness_scores)
        next_gen = []
        for i in range(0, POP_SIZE, 2):
            p1, p2 = selected[i], selected[(i + 1) % POP_SIZE]
            c1, c2 = crossover(p1, p2)
            next_gen.append(mutation(c1))
            next_gen.append(mutation(c2))

        population = np.array(next_gen[:POP_SIZE])

    open_sites = np.where(best_overall_ind == 1)[0]
    fixed_cost = np.sum(OPENING_COSTS[open_sites])
    transport_cost = best_overall_cost - fixed_cost


    print("OPTIMAL WAREHOUSE PLACEMENT FOUND")
    print()
    print(f"Binary Vector Selection : {best_overall_ind.tolist()}")
    print(f"Open Warehouse Sites    : {[int(x) for x in open_sites]} (Total: {len(open_sites)}/{MAX_WAREHOUSES})")
    print()
    print(f"Fixed Opening Costs     : {fixed_cost:.2f}")
    print(f"Total Transport Costs   : {transport_cost:.2f}")
    print(f"MINIMUM TOTAL LOGISTICS COST: {best_overall_cost:.2f}")

if __name__ == "__main__":
    run_facility_location_ga()