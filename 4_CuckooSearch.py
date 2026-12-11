
import random
import math

# ------------------------------------------
# SMART HOSPITAL MANAGEMENT
# CUCKOO SEARCH ALGORITHM
# ------------------------------------------

# Objective function: Minimize patient waiting time
def waiting_time(doctors):
    d1, d2, d3 = doctors

    return (120 / d1) + (90 / d2) + (60 / d3)


# Generate a random valid doctor allocation
def generate_solution(total_doctors):
    doctors = [1, 1, 1]

    remaining = total_doctors - 3

    for _ in range(remaining):
        department = random.randint(0, 2)
        doctors[department] += 1

    return doctors


# Repair solution to satisfy constraints
def repair_solution(solution, total_doctors):
    # Every department must have at least one doctor
    solution = [max(1, x) for x in solution]

    # Number of doctors available after minimum allocation
    remaining = total_doctors - 3

    # Calculate extra doctors in each department
    extras = [solution[i] - 1 for i in range(3)]

    if sum(extras) == 0:
        extras = [1, 1, 1]

    # Scale extras to match available doctors
    scaled = [
        extras[i] * remaining / sum(extras)
        for i in range(3)
    ]

    # Convert to integers
    integer_extras = [math.floor(x) for x in scaled]

    # Distribute remaining doctors
    leftover = remaining - sum(integer_extras)

    fractions = [
        scaled[i] - integer_extras[i]
        for i in range(3)
    ]

    order = sorted(
        range(3),
        key=lambda i: fractions[i],
        reverse=True
    )

    for i in order[:leftover]:
        integer_extras[i] += 1

    return [integer_extras[i] + 1 for i in range(3)]


# Generate Levy flight step using Mantegna's algorithm
def levy_flight(beta=1.5):
    numerator = (
        math.gamma(1 + beta)
        * math.sin(math.pi * beta / 2)
    )

    denominator = (
        math.gamma((1 + beta) / 2)
        * beta
        * 2 ** ((beta - 1) / 2)
    )

    sigma = (numerator / denominator) ** (1 / beta)

    u = random.gauss(0, sigma)
    v = random.gauss(0, 1)

    step = u / (abs(v) ** (1 / beta))

    return step


# Cuckoo Search Algorithm
def cuckoo_search(total_doctors):

    # Algorithm parameters
    N = 20              # Number of nests
    Pa = 0.25           # Discovery probability
    MAX_ITER = 100      # Maximum iterations

    # Fixed seed for reproducible output
    random.seed(42)

    # Initialize nests
    nests = []

    for _ in range(N):
        nest = generate_solution(total_doctors)
        nests.append(nest)

    # Evaluate initial fitness
    fitness = [waiting_time(nest) for nest in nests]

    # Find initial best solution
    best_index = fitness.index(min(fitness))
    best_nest = nests[best_index].copy()
    best_fitness = fitness[best_index]

    # Main loop
    for iteration in range(MAX_ITER):

        # Generate new cuckoo solutions
        for i in range(N):

            current = nests[i]

            # Generate new solution using Levy flight
            step = levy_flight()

            new_solution = []

            for j in range(3):
                value = (
                    current[j]
                    + step
                    * random.uniform(-1, 1)
                    * (total_doctors * 0.15)
                )

                new_solution.append(value)

            # Repair solution
            new_solution = repair_solution(
                new_solution,
                total_doctors
            )

            new_fitness = waiting_time(new_solution)

            # Randomly select host nest
            host = random.randint(0, N - 1)

            # Replace host if new solution is better
            if new_fitness < waiting_time(nests[host]):
                nests[host] = new_solution

        # Abandon poor nests
        number_to_abandon = max(1, int(Pa * N))

        # Sort nests by waiting time (worst first)
        sorted_indices = sorted(
            range(N),
            key=lambda i: waiting_time(nests[i]),
            reverse=True
        )

        worst_nests = sorted_indices[:number_to_abandon]

        # Generate new nests
        for index in worst_nests:
            nests[index] = generate_solution(total_doctors)

        # Find best nest in current population
        current_best = min(
            nests,
            key=waiting_time
        )

        current_fitness = waiting_time(current_best)

        # Preserve global best solution
        if current_fitness < best_fitness:
            best_nest = current_best.copy()
            best_fitness = current_fitness

    return best_nest, best_fitness


# ------------------------------------------
# MAIN PROGRAM
# ------------------------------------------

print("SMART HOSPITAL MANAGEMENT")
print("Using Cuckoo Search Algorithm")
print("--------------------------------")

total_doctors = int(
    input("Enter total number of doctors: ")
)

# At least one doctor is required
# in each of the three departments
if total_doctors < 3:

    print("Error: Minimum 3 doctors are required.")

else:

    best_solution, minimum_waiting_time = cuckoo_search(
        total_doctors
    )

    print("\nOPTIMAL DOCTOR ALLOCATION")
    print("--------------------------------")

    print("General Medicine :", best_solution[0], "doctors")
    print("Cardiology       :", best_solution[1], "doctors")
    print("Orthopedics      :", best_solution[2], "doctors")

    print("--------------------------------")
    print("Total Doctors    :", sum(best_solution))

    print(
        "Minimum Waiting Time Score:",
        round(minimum_waiting_time, 2)
    )
