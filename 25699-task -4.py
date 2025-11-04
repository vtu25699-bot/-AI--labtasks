# Minimax Algorithm Implementation

def minimax(depth, node_index, is_maximizing, scores, max_depth):
    # Base condition: If we reach a leaf node, return its value
    if depth == max_depth:
        return scores[node_index]

    if is_maximizing:
        best = float('-inf')

        # The maximizing player chooses the maximum value
        for i in range(2):
            val = minimax(depth + 1, node_index * 2 + i, False, scores, max_depth)
            best = max(best, val)
        return best

    else:
        best = float('inf')

        # The minimizing player chooses the minimum value
        for i in range(2):
            val = minimax(depth + 1, node_index * 2 + i, True, scores, max_depth)
            best = min(best, val)
        return best


# Example Game Tree (leaf node scores)
# (Binary tree with depth 3 → 8 leaf nodes)
scores = [3, 5, 2, 9, 12, 5, 23, 23]
max_depth = 3

# Call minimax for the root node
best_value = minimax(0, 0, True, scores, max_depth)

print("Leaf node values:", scores)
print("The optimal value (best outcome for maximizing player):", best_value)
