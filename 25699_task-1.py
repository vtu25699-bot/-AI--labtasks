from collections import deque

# Graph represented as an adjacency list
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

# Breadth First Search (BFS)
def bfs(graph, start):
    visited = set()           # To keep track of visited nodes
    queue = deque([start])    # Use queue for BFS

    print("BFS Traversal:", end=" ")
    while queue:
        node = queue.popleft()
        if node not in visited:
            print(node, end=" ")
            visited.add(node)
            queue.extend(graph[node])  # Add all adjacent nodes
    print()

# Depth First Search (DFS) - Recursive
def dfs_recursive(graph, node, visited=None):
    if visited is None:
        visited = set()
        print("DFS Traversal:", end=" ")
    if node not in visited:
        print(node, end=" ")
        visited.add(node)
        for neighbor in graph[node]:
            dfs_recursive(graph, neighbor, visited)
    return visited

# Depth First Search (DFS) - Using Stack (Iterative)
def dfs_iterative(graph, start):
    visited = set()
    stack = [start]

    print("DFS (Iterative) Traversal:", end=" ")
    while stack:
        node = stack.pop()
        if node not in visited:
            print(node, end=" ")
            visited.add(node)
            stack.extend(reversed(graph[node]))  # Reverse to maintain order
    print()


# ---- Run the algorithms ----
bfs(graph, 'A')
dfs_recursive(graph, 'A')
print()  # for clean output
dfs_iterative(graph, 'A')
