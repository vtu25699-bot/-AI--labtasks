# N-Color Graph Problem using Backtracking

def is_safe(node, color, graph, colors, c):
    """Check if assigning color c to node is valid."""
    for neighbor in range(len(graph)):
        if graph[node][neighbor] == 1 and colors[neighbor] == c:
            return False
    return True


def solve_coloring(graph, m, colors, node=0):
    """Recursive function to solve graph coloring."""
    if node == len(graph):
        return True  # All vertices colored successfully

    for c in range(1, m + 1):
        if is_safe(node, color=c, graph=graph, colors=colors, c=c):
            colors[node] = c
            if solve_coloring(graph, m, colors, node + 1):
                return True
            colors[node] = 0  # Backtrack

    return False


def graph_coloring(graph, m):
    """Main function to solve the N-color graph problem."""
    colors = [0] * len(graph)
    if solve_coloring(graph, m, colors, 0):
        print(f"Graph can be colored with {m} colors:")
        for i, c in enumerate(colors):
            print(f"Vertex {i} ---> Color {c}")
    else:
        print(f"Graph cannot be colored with {m} colors.")


# ---- Example Graph ----
# Adjacency Matrix Representation
# 4 vertices: 0–1–2–3 forming a square
graph = [
    [0, 1, 1, 1],
    [1, 0, 1, 0],
    [1, 1, 0, 1],
    [1, 0, 1, 0]
]

m = 3  # Number of available colors

graph_coloring(graph, m)
