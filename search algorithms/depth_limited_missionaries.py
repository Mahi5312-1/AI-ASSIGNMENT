#se24ucse112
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


def get_successors(state):
    M, C, boat = state
    moves = []
    options = [(1,0),(2,0),(0,1),(0,2),(1,1)]

    for m, c in options:
        if boat == 1:
            new_state = (M - m, C - c, 0)
        else:
            new_state = (M + m, C + c, 1)

        if is_valid(new_state[0], new_state[1]):
            moves.append(new_state)

    return moves


def depth_limited(state, goal, depth, limit, path, visited):
    
    if state == goal:
        print("DEPTH LIMITED FOUND SOLUTION")
        for step in path + [state]:
            print(step)
        return True

    if depth >= limit:
        return False

    visited.add(state)

    for next_state in get_successors(state):
        if next_state not in visited:
            if depth_limited(next_state, goal, depth+1, limit, path + [state], visited):
                return True

    visited.remove(state)
    return False


start = (3,3,1)
goal = (0,0,0)

limit = 15

if not depth_limited(start, goal, 0, limit, [], set()):
    print("No solution found within depth limit.")