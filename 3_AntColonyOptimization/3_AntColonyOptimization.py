import random

def ant_colony_optimization(airports, distances, source, destination, m, N, alpha, beta, rho, Q):
    pheromones = {}

    # Only initialize pheromones for valid connections
    for i in airports:
        for j in airports:
            if i != j and j in distances.get(i, {}):
                pheromones[(i, j)] = 1.0

    best_route = None
    best_distance = float('inf')

    for iteration in range(N):
        ant_routes_this_iteration = []

        for ant in range(m):
            current_airport = source
            visited = [current_airport]
            total_distance = 0

            while current_airport != destination:
                # Find neighbors that haven't been visited AND have a direct connection
                unvisited = [
                    airport for airport in airports
                    if airport not in visited and airport in distances.get(current_airport, {})
                ]

                # Dead end reached before destination
                if not unvisited:
                    break

                probabilities = []
                prob_sum = 0.0

                for neighbor in unvisited:
                    dist = distances[current_airport][neighbor]
                    pheromone = pheromones[(current_airport, neighbor)]

                    # Fixed missing math operators
                    attractiveness = (pheromone ** alpha) * ((1.0 / dist) ** beta)
                    probabilities.append((neighbor, attractiveness))
                    prob_sum += attractiveness

                random_choice = random.uniform(0, prob_sum)
                cumulative_prob = 0.0
                next_airport = None

                for neighbor, attractiveness in probabilities:
                    cumulative_prob += attractiveness
                    if random_choice <= cumulative_prob:
                        next_airport = neighbor
                        break

                total_distance += distances[current_airport][next_airport]
                current_airport = next_airport
                visited.append(current_airport)

            # Only log route if the ant successfully reached the destination
            if visited[-1] == destination:
                ant_routes_this_iteration.append((visited, total_distance))

                if total_distance < best_distance:
                    best_distance = total_distance
                    best_route = list(visited)

        # Evaporate pheromones (Fixed syntax)
        for route_key in pheromones:
            pheromones[route_key] *= (1.0 - rho)

        # Deposit new pheromones for successful routes
        for route, distance in ant_routes_this_iteration:
            deposit_amount = Q / distance

            # Fixed loop syntax
            for i in range(len(route) - 1):
                from_airport = route[i]
                to_airport = route[i + 1]
                pheromones[(from_airport, to_airport)] += deposit_amount
                pheromones[(to_airport, from_airport)] += deposit_amount

        # Print progress
        if best_route:
            print(f"Iteration {iteration + 1:02d}/{N} | Best Distance: {best_distance:4d} miles | Route: {' -> '.join(best_route)}")
        else:
            print(f"Iteration {iteration + 1:02d}/{N} | No valid route found yet.")

    return best_route, best_distance

if __name__ == "__main__":
    # Expanded list of airports
    airports_list = ['SEA', 'SFO', 'LAX', 'PHX', 'DEN', 'ORD', 'DFW', 'ATL', 'MIA', 'JFK', 'BOS']

    # Define direct flights only (Distance in miles)
    flight_connections = [
        ('SEA', 'SFO', 679), ('SEA', 'DEN', 1024), ('SEA', 'ORD', 1739),
        ('SFO', 'LAX', 337), ('SFO', 'DEN', 967),
        ('LAX', 'PHX', 370), ('LAX', 'DFW', 1235),
        ('PHX', 'DEN', 602), ('PHX', 'DFW', 868),
        ('DEN', 'ORD', 888), ('DEN', 'DFW', 641),
        ('ORD', 'DFW', 802), ('ORD', 'ATL', 606), ('ORD', 'JFK', 740), ('ORD', 'BOS', 867),
        ('DFW', 'ATL', 731), ('DFW', 'MIA', 1121),
        ('ATL', 'MIA', 594), ('ATL', 'JFK', 760),
        ('MIA', 'JFK', 1089),
        ('JFK', 'BOS', 187)
    ]

    # Automatically build a symmetric distance matrix
    distance_matrix = {airport: {} for airport in airports_list}
    for a1, a2, dist in flight_connections:
        distance_matrix[a1][a2] = dist
        distance_matrix[a2][a1] = dist

    m = 25          # Ants per iteration
    N = 50          # Number of iterations
    alpha = 1.0
    beta = 2.0
    rho = 0.5
    Q = 1000

    print(f"Available airports: {', '.join(airports_list)}")

    source_airport = ""
    while source_airport not in airports_list:
        source_airport = input("Enter source airport (e.g., SEA): ").strip().upper()

    destination_airport = ""
    while destination_airport not in airports_list:
        destination_airport = input("Enter destination airport (e.g., MIA): ").strip().upper()
        if destination_airport == source_airport:
            print("Destination cannot be the same as the source.")
            destination_airport = ""

    print(f"\nFinding optimal route from {source_airport} to {destination_airport}...\n")

    final_route, final_distance = ant_colony_optimization(
        airports_list, distance_matrix, source_airport, destination_airport,
        m, N, alpha, beta, rho, Q
    )

    print("\n" + "="*40)
    print("FINAL RESULTS")
    if final_route:
        print(f"Best Route Found: {' -> '.join(final_route)}")
        print(f"Total Distance:   {final_distance} miles")
    else:
        print("No route found (nodes might be disconnected).")
    print("="*40)