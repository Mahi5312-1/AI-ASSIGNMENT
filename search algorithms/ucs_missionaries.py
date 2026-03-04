#se24ucse112
def is_valid(M, C):
    if M < 0 or C < 0 or M > 3 or C > 3:
        return False
    
    #missionaries eaten on left
    if M > 0 and M < C:
        return False
    
    #missionaries eaten on right
    M_right = 3 - M
    C_right = 3 - C
    if M_right > 0 and M_right < C_right:
        return False
    
    return True


def get_successors(state):
    M, C, boat = state
    moves = []

    #possible boat moves (M, C)
    options = [(1,0),(2,0),(0,1),(0,2),(1,1)]

    for m, c in options:
        if boat == 1:#boat on left
            new_state = (M - m, C - c, 0)
        else:#boat on right
            new_state = (M + m, C + c, 1)

        if is_valid(new_state[0], new_state[1]):
            moves.append(new_state)

    return moves

import heapq


def ucs():
    start = (3,3,1)
    goal = (0,0,0)

    pq = []
    heapq.heappush(pq, (0, start, []))
    visited = set()
    explored = 0

    while pq:
        cost, state, path = heapq.heappop(pq)
        explored += 1

        if state == goal:
            print("UCS FOUND SOLUTION")
            for step in path + [state]:
                print(step)
            print("Cost:", cost)
            print("States explored:", explored)
            return

        if state in visited:
            continue
        
        visited.add(state)

        for next_state in get_successors(state):
            heapq.heappush(pq, (cost+1, next_state, path + [state]))

ucs()