import random
import math

# ---- Problem Setup ----
# Distances between cities (symmetric TSP)
distance_matrix = [
    [0, 2, 2, 5, 7],
    [2, 0, 4, 8, 2],
    [2, 4, 0, 1, 3],
    [5, 8, 1, 0, 2],
    [7, 2, 3, 2, 0]
]

NUM_CITIES = len(distance_matrix)
NUM_ANTS = 5
NUM_ITERATIONS = 50
ALPHA = 1.0     # Importance of pheromone
BETA = 5.0      # Importance of distance
EVAPORATION = 0.5
Q = 100         # Pheromone deposit factor

# Initialize pheromone levels
pheromone = [[1 for _ in range(NUM_CITIES)] for _ in range(NUM_CITIES)]


# ---- Helper Functions ----
def calculate_route_length(route):
    """Compute the total distance of a given route."""
    length = 0
    for i in range(len(route) - 1):
        length += distance_matrix[route[i]][route[i + 1]]
    length += distance_matrix[route[-1]][route[0]]  # Return to start city
    return length


def select_next_city(visited, current_city):
    """Choose the next city based on pheromone and distance probabilities."""
    probabilities = []
    denominator = 0

    for city in range(NUM_CITIES):
        if city not in visited:
            pher = pheromone[current_city][city] ** ALPHA
            heuristic = (1 / distance_matrix[current_city][city]) ** BETA
            denominator += pher * heuristic

    for city in range(NUM_CITIES):
        if city in visited:
            probabilities.append(0)
        else:
            pher = pheromone[current_city][city] ** ALPHA
            heuristic = (1 / distance_matrix[current_city][city]) ** BETA
            probabilities.append((pher * heuristic) / denominator)

    # Roulette wheel selection
    r = random.random()
    cumulative = 0
    for i, prob in enumerate(probabilities):
        cumulative += prob
        if r <= cumulative:
            return i
    return random.choice([c for c in range(NUM_CITIES) if c not in visited])


# ---- ACO Main Algorithm ----
best_route = None
best_length = float('inf')

for iteration in range(NUM_ITERATIONS):
    all_routes = []
    all_lengths = []

    for ant in range(NUM_ANTS):
        start_city = random.randint(0, NUM_CITIES - 1)
        route = [start_city]

        while len(route) < NUM_CITIES:
            next_city = select_next_city(route, route[-1])
            route.append(next_city)

        length = calculate_route_length(route)
        all_routes.append(route)
        all_lengths.append(length)

        if length < best_length:
            best_length = length
            best_route = rou_
