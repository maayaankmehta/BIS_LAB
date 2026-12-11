
import random

# Step 1: Take user input
shifts = ["Morning", "Evening", "Night"]

n = int(input("Enter number of employees: "))

employees = []
availability = {}
preference = {}

for i in range(n):
    e = input(f"\nEnter employee {i+1} name: ")
    employees.append(e)

    print("1. Morning  2. Evening  3. Night")

    choices = input("Enter available shift numbers: ").split()

    availability[e] = [shifts[int(c)-1] for c in choices]

    p = int(input("Enter preferred shift number: "))
    preference[e] = shifts[p-1]

    if preference[e] not in availability[e]:
        print("Preferred shift must be available!")
        exit()

required = int(input("\nEmployees required per shift: "))

population_size = int(input("Enter population size: "))
generations = int(input("Enter number of generations: "))

crossover_rate = float(input("Enter crossover rate (0-1): "))
mutation_rate = float(input("Enter mutation rate (0-1): "))

# Check basic feasibility
if n < 3 * required:
    print("\nNot enough employees for all shifts!")
    exit()


# Step 2: Gene Expression
def express(chromosome):

    schedule = {s: [] for s in shifts}

    # Assign employees using chromosome order
    def assign(pos, used):

        if pos == 3 * required:
            return True

        shift = shifts[pos // required]

        for e in chromosome:

            if e not in used and shift in availability[e]:

                schedule[shift].append(e)
                used.add(e)

                if assign(pos + 1, used):
                    return True

                used.remove(e)
                schedule[shift].pop()

        return False

    if assign(0, set()):
        return schedule

    return None


# Step 3: Fitness Evaluation
def fitness(chromosome):

    schedule = express(chromosome)

    if schedule is None:
        return -1

    matches = 0
    total = 0

    for s in shifts:
        for e in schedule[s]:

            total += 1

            if preference[e] == s:
                matches += 1

    return (matches / total) * 100


# Step 4: Selection
def selection(population):

    candidates = random.sample(
        population, min(3, len(population))
    )

    return max(candidates, key=fitness)


# Step 5: Crossover
def crossover(p1, p2):

    if len(p1) < 2:
        return p1[:]

    a, b = sorted(random.sample(range(len(p1)), 2))

    child = [None] * len(p1)

    child[a:b+1] = p1[a:b+1]

    remaining = [e for e in p2 if e not in child]

    j = 0

    for i in range(len(child)):
        if child[i] is None:
            child[i] = remaining[j]
            j += 1

    return child


# Step 6: Mutation
def mutation(chromosome):

    if len(chromosome) >= 2:
        a, b = random.sample(range(len(chromosome)), 2)

        chromosome[a], chromosome[b] = (
            chromosome[b], chromosome[a]
        )

    return chromosome


# Step 7: Initialize population
population = []

for i in range(population_size):

    chromosome = employees[:]
    random.shuffle(chromosome)

    population.append(chromosome)


# Step 8: Evolution
for gen in range(generations):

    new_population = []

    # Elitism: preserve best chromosome
    best = max(population, key=fitness)
    new_population.append(best[:])

    while len(new_population) < population_size:

        p1 = selection(population)
        p2 = selection(population)

        # Crossover
        if random.random() < crossover_rate:
            child = crossover(p1, p2)
        else:
            child = p1[:]

        # Mutation
        if random.random() < mutation_rate:
            child = mutation(child)

        new_population.append(child)

    population = new_population


# Step 9: Find best solution
best = max(population, key=fitness)
best_schedule = express(best)


# Step 10: Display output
if best_schedule is None:

    print("\nNo valid schedule possible!")

else:

    print("\n===== OPTIMIZED EMPLOYEE SCHEDULE =====")

    for s in shifts:
        print(s, ":", ", ".join(best_schedule[s]))

    assigned = sum(len(best_schedule[s]) for s in shifts)

    print("\nFitness Score:", round(fitness(best), 2))
    print("Total Employees:", n)
    print("Total Assigned:", assigned)
    print("Unassigned Employees:", n - assigned)

    print("=======================================")
