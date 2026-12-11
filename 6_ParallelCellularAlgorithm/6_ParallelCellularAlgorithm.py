
import random

# Step 1: Take input
n = int(input("Enter number of employees: "))

employees = []
availability = {}

shifts = ["Morning", "Evening", "Night"]

for i in range(n):
    e = input(f"\nEnter employee {i+1} name: ")
    employees.append(e)

    print("1. Morning  2. Evening  3. Night")
    choices = input("Enter available shift numbers: ").split()

    availability[e] = [
        shifts[int(c)-1] for c in choices
    ]

required = int(input("\nEmployees required per shift: "))
CELLS = int(input("Enter number of cells: "))
ITERATIONS = int(input("Enter maximum iterations: "))


# Step 2: Generate valid schedule
def generate_schedule():
    order = employees[:]
    random.shuffle(order)

    schedule = {s: [] for s in shifts}

    def assign(i):
        if i == len(order):
            return True

        e = order[i]
        options = availability[e][:]
        random.shuffle(options)

        for s in options:
            if len(schedule[s]) < required:
                schedule[s].append(e)

                if assign(i + 1):
                    return True

                schedule[s].pop()

        return False

    if assign(0):
        return schedule

    return None


# Step 3: Calculate fitness
def fitness(schedule):
    if schedule is None:
        return -1

    return 100


# Step 4: Update schedule
def update(schedule):
    new = {s: schedule[s][:] for s in shifts}

    a, b = random.sample(shifts, 2)
    i = random.randrange(required)
    j = random.randrange(required)

    e1, e2 = new[a][i], new[b][j]

    if b in availability[e1] and a in availability[e2]:
        new[a][i], new[b][j] = e2, e1

    return new


# Step 5: Initialize population
population = []

for i in range(CELLS):
    s = generate_schedule()
    if s is not None:
        population.append(s)

if not population:
    print("\nNo valid schedule possible!")

else:
    scores = [fitness(s) for s in population]

    # Step 6: Cellular optimization
    for iteration in range(ITERATIONS):

        new_population = []

        for i in range(len(population)):

            left = (i - 1) % len(population)
            right = (i + 1) % len(population)

            neighbor = max(
                [left, right],
                key=lambda x: scores[x]
            )

            candidate = update(
                random.choice([population[i], population[neighbor]])
            )

            if fitness(candidate) >= scores[i]:
                new_population.append(candidate)
            else:
                new_population.append(population[i])

        population = new_population
        scores = [fitness(s) for s in population]

    # Step 7: Display best schedule
    best = population[scores.index(max(scores))]

    print("\n========== OPTIMIZED EMPLOYEE SCHEDULE ==========")

    for s in shifts:
        print(s, ":", ", ".join(best[s]))

    print("\nFitness Score:", fitness(best))
    print("Total Employees:", n)
    print("Total Assigned:", sum(len(best[s]) for s in shifts))
    print("Unassigned Employees:",
          n - sum(len(best[s]) for s in shifts))

    print("================================================")
