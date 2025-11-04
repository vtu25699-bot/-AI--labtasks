# N-Queens Problem using Backtracking

def print_solution(board):
    """Helper function to print the chessboard."""
    n = len(board)
    for i in range(n):
        row = ""
        for j in range(n):
            if board[i] == j:
                row += " Q "
            else:
                row += " . "
        print(row)
    print("\n")


def is_safe(board, row, col):
    """Check if a queen can be placed at board[row][col]."""
    for i in range(row):
        # Check column conflict
        if board[i] == col:
            return False
        # Check diagonal conflicts
        if abs(board[i] - col) == abs(i - row):
            return False
    return True


def solve_nqueens_util(board, row, n, solutions):
    """Recursive utility function to place queens."""
    if row == n:
        # All queens placed successfully
        solutions.append(board.copy())
        return

    for col in range(n):
        if is_safe(board, row, col):
            board[row] = col
            solve_nqueens_util(board, row + 1, n, solutions)
            board[row] = -1  # Backtrack


def solve_nqueens(n):
    """Main function to solve N-Queens problem."""
    board = [-1] * n  # board[i] = column of queen in row i
    solutions = []
    solve_nqueens_util(board, 0, n, solutions)

    if not solutions:
        print("No solution exists.")
    else:
        print(f"Total Solutions for {n}-Queens: {len(solutions)}\n")
        for sol in solutions:
            print_solution(sol)


# ---- Run the program ----
n = 4  # You can change this value to any N
solve_nqueens(n)
