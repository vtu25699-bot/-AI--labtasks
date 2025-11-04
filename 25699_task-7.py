# Monkey-Banana Problem using simple state representation and search

class State:
    def __init__(self, monkey_pos, box_pos, monkey_on_box, has_banana):
        self.monkey_pos = monkey_pos   # 'A', 'B', or 'C'
        self.box_pos = box_pos         # 'A', 'B', or 'C'
        self.monkey_on_box = monkey_on_box  # True/False
        self.has_banana = has_banana        # True/False

    def is_goal(self):
        # Goal: Monkey has the banana
        return self.has_banana

    def __repr__(self):
        return f"(Monkey:{self.monkey_pos}, Box:{self.box_pos}, OnBox:{self.monkey_on_box}, Banana:{self.has_banana})"


def get_successors(state):
    """Generate possible next actions from current state."""
    successors = []

    # Move actions
    for pos in ['A', 'B', 'C']:
        if pos != state.monkey_pos:
            successors.append(("Move to " + pos, 
                               State(pos, state.box_pos, False, state.has_banana)))

    # Push box if at same position and not on box
    if state.monkey_pos == state.box_pos and not state.monkey_on_box:
        for pos in ['A', 'B', 'C']:
            if pos != state.monkey_pos:
                successors.append(("Push box to " + pos, 
                                   State(pos, pos, False, state.has_banana)))

    # Climb on box
    if state.monkey_pos == state.box_pos and not state.monkey_on_box:
        successors.append(("Climb on box", 
                           State(state.monkey_pos, state.box_pos, True, state.has_banana)))

    # Get banana
    if state.monkey_pos == 'B' and state.box_pos == 'B' and state.monkey_on_box:
        successors.append(("Grab banana", 
                           State(state.monkey_pos, state.box_pos, True, True)))

    return successors


def monkey_banana_problem():
    """Simple state-space search to find sequence of actions."""
    start = State(monkey_pos='A', box_pos='C', monkey_on_box=False, has_banana=False)
    frontier = [(start, [])]
    visited = set()

    while frontier:
        current_state, path = frontier.pop(0)

        # Goal check
        if current_state.is_goal():
            return path + [("Goal Reached", current_state)]

        visited.add((current_state.monkey_pos, current_state.box_pos, current_state.monkey_on_box, current_state.has_banana))

        for action, next_state in get_successors(current_state):
            next_tuple = (next_state.monkey_pos, next_state.box_pos, next_state.monkey_on_box, next_state.has_banana)
            if next_tuple not in visited:
                frontier.append((next_state, path + [(action, next_state)]))

    return None


# ---- Run the program ----
solution = monkey_banana_problem()

print("Monkey–Banana Problem Solution:\n")
if solution:
    for step, state in solution:
        print(f"{step} => {state}")
else:
    print("No solution found.")
