from heapq import heappop, heappush

# Example weighted graph (Adjacency list format)
graph = {
    'A': {'B': 1, 'C': 3},
    'B': {'D': 1, 'E': 5},
    'C': {'F': 2},
    'D': {'E': 1, 'G': 4},
    'E': {'G': 1},
    'F': {'G': 2},
    'G': {}
}

# Heuristic values (estimated cost from node to goal)
# You can adjust these based on your problem
heuristic = {
    'A': 7,
    'B': 6,
    'C': 5,
    'D': 4,
    'E': 2,
    'F': 3,
    'G': 0
}

def a_star(graph, start, goal, heuristic):
    open_list = []
    heappush(open_list, (0, start))  # (f_cost, node)
    came_from = {}
    g_cost = {node: float('inf') for node in graph}
    g_cost[start] = 0
    f_cost = {node: float('inf') for node in graph}
    f_cost[start] = heuristic[start]

    while open_list:
        _, current = heappop(open_list)

        if current == goal:
            # Reconstruct path
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            path.reverse()
            return path, g_cost[goal]

        for neighbor, cost in graph[current].items():
            tentative_g = g_cost[current] + cost
            if tentative_g < g_cost[neighbor]:
                came_from[neighbor] = current
                g_cost[neighbor] = tentative_g
                f_cost[neighbor] = tentative_g + heuristic[neighbor]
                heappush(open_list, (f_cost[neighbor], neighbor))

    return None, float('inf')  # No path found


# Example usage
start_node = 'A'
goal_node = 'G'

path, cost = a_star(graph, start_node, goal_node, heuristic)

if path:
    print("Shortest path found by A*:", " -> ".join(path))
    print("Total cost:", cost)
else:
    print("No path found.")
