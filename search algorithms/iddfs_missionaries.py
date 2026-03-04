#se24ucse112
#check  state is valid
def is_valid(M, C):
    if M < 0 or C < 0 or M > 3 or C > 3:
        return False
    if M > 0 and M < C:
        return False
    M_right = 3 - M
    C_right = 3 - C
    if M_right > 0 and M_right < C_right:
        return False
    return True


#generate next possible states
def get_successors(state):
    M, C, boat = state
    moves = [(1,0), (2,0), (0,1), (0,2), (1,1)]
    successors = []

    for m, c in moves:
        if boat == 1:#boat on left
            new_state = (M - m, C - c, 0)
        else:#boat on right
            new_state = (M + m, C + c, 1)

        if is_valid(new_state[0], new_state[1]):
            successors.append(new_state)

    return successors


#depth limited DFS
def depth_limited_dfs(state, goal, limit, path, visited):
    if state == goal:
        return path

    if limit <= 0:
        return None

    visited.add(state)

    for successor in get_successors(state):
        if successor not in visited:
            result = depth_limited_dfs(
                successor,
                goal,
                limit - 1,
                path + [successor],
                visited.copy()
            )
            if result:
                return result

    return None


#iterative deepening DFS
def iddfs(start, goal, max_depth):
    for depth in range(max_depth + 1):
        result = depth_limited_dfs(start, goal, depth, [start], set())
        if result:
            print(f"Trying depth limit: {depth} → SOLUTION FOUND\n")
            return result, depth
        else:
            print(f"Trying depth limit: {depth} → No solution")

    return None, None


 

if __name__ == "__main__":
    start_state = (3, 3, 1)
    goal_state = (0, 0, 0)

    solution, depth = iddfs(start_state, goal_state, 20)

    if solution:
        print("IDDFS FOUND SOLUTION:")
        for state in solution:
            print(state)
        print("\nDepth reached:", depth)
    else:
        print("No solution found.")