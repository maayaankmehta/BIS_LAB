
import random
import math

# Calculate distance between two locations
def distance(a, b):
    return math.sqrt((a[0] - b[0])**2 +
                     (a[1] - b[1])**2)

# Calculate total delivery route distance
def fitness(route, locations):
    total = 0
    path = [0] + route + [0]

    for i in range(len(path) - 1):
        total += distance(locations[path[i]],
                          locations[path[i + 1]])

    return total

# Generate a new route using two parent routes
def crossover(parent1, parent2):
    n = len(parent1)

    if n < 2:
        return parent1[:]

    left, right = sorted(random.sample(range(n), 2))

    child = [None] * n
    child[left:right + 1] = parent1[left:right + 1]

    remaining = [x for x in parent2 if x not in child]

    j = 0
    for i in range(n):
        if child[i] is None:
            child[i] = remaining[j]
            j += 1

    return child

# Grey Wolf Optimizer
def GWO(locations, N, MAX_ITER):

    n = len(locations) - 1

    # Initialize wolves
    wolves = [
        random.sample(range(1, n + 1), n)
        for _ in range(N)
    ]

    for iteration in range(MAX_ITER):

        # Sort wolves based on fitness
        wolves.sort(key=lambda w: fitness(w, locations))

        # Select Alpha, Beta and Delta
        alpha = wolves[0][:]
        beta = wolves[1][:]
        delta = wolves[2][:]

        new_wolves = []

        for wolf in wolves:

            candidates = [wolf[:]]

            # Generate routes using three leaders
            for leader in [alpha, beta, delta]:

                new_route = crossover(wolf, leader)

                # Random route modification (swap)
                if len(new_route) >= 2:
                    i, j = random.sample(
                        range(len(new_route)), 2
                    )
                    new_route[i], new_route[j] = (
                        new_route[j], new_route[i]
                    )

                candidates.append(new_route)

            # Select the best candidate
            best_route = min(
                candidates,
                key=lambda w: fitness(w, locations)
            )

            new_wolves.append(best_route)

        wolves = new_wolves

    # Find final best route
    best_route = min(
        wolves,
        key=lambda w: fitness(w, locations)
    )

    return best_route, fitness(best_route, locations)


# Main Program
random.seed(42)

print("FOOD DELIVERY ROUTE OPTIMIZATION USING GWO")

n = int(input("Enter number of customers: "))

locations = []

print("\nEnter restaurant coordinates (x y):")
x, y = map(float, input().split())
locations.append((x, y))

for i in range(1, n + 1):
    print(f"Enter coordinates of Customer {i} (x y):")
    x, y = map(float, input().split())
    locations.append((x, y))

N = int(input("\nEnter number of wolves (minimum 3): "))
MAX_ITER = int(input("Enter maximum iterations: "))

if n < 1 or N < 3 or MAX_ITER < 1:
    print("Invalid input!")
else:
    best_route, min_distance = GWO(
        locations, N, MAX_ITER
    )

    print("\n----- OPTIMAL DELIVERY ROUTE -----")

    print("Restaurant", end="")

    for customer in best_route:
        print(f" -> Customer {customer}", end="")

    print(" -> Restaurant")

    print("\nMinimum Delivery Distance:",
          round(min_distance, 2))
