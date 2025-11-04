# Weighted Graph represented as an adjacency dictionary
graph = {
    'A': {'B': 4, 'C': 3},
    'B': {'D': 2, 'E': 1},
    'C': {'F': 5},
    'D': {},
    'E': {'F': 3},
    'F': {}
}

def calculate_path_cost(graph, path):
    """Calculate the cost of a specific path (like A -> B -> E -> F)."""
    cost = 0
    for i in range(len(path) - 1):
        node = path[i]
        next_node = path[i + 1]
        if next_node in graph[node]:
            cost += graph[node][next_node]
        else:
            print(f"No direct path from {node} to {next_node}.")
            return None
    return cost

def total_graph_cost(graph):
    """Calculate total cost of all edges in the graph."""
    total = 0
    for node in graph:
        for neighbor, weight in graph[node].items():
            total += weight
    return total

# Example usage:
path = ['A', 'B', 'E', 'F']  # Specific path

path_cost = calculate_path_cost(graph, path)
total_cost = total_graph_cost(graph)

print("Graph:", graph)
if path_cost is not None:
    print(f"Cost of path {' -> '.join(path)} = {path_cost}")
print(f"Total cost of all edges in graph = {total_cost}")
