from collections import deque

def is_solvable(puzzle):
    inv_count = 0
    arr = [num for row in puzzle for num in row if num != 0]
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] > arr[j]:
                inv_count += 1
    return inv_count % 2 == 0

def get_neighbors(state):
    moves = []
    n = 3
    i, j = [(r, c) for r in range(n) for c in range(n) if state[r][c] == 0][0]
    directions = [(-1,0),(1,0),(0,-1),(0,1)]
    for dr, dc in directions:
        r, c = i+dr, j+dc
        if 0 <= r < n and 0 <= c < n:
            new_state = [list(row) for row in state]
            new_state[i][j], new_state[r][c] = new_state[r][c], new_state[i][j]
            moves.append(tuple(tuple(row) for row in new_state))
    return moves

def bfs(start, goal):
    if not is_solvable(start):
        return None
    queue = deque([(tuple(tuple(row) for row in start), [])])
    visited = set()
    while queue:
        state, path = queue.popleft()
        if state == tuple(tuple(row) for row in goal):
            return path + [state]
        if state in visited:
            continue
        visited.add(state)
        for neighbor in get_neighbors(state):
            queue.append((neighbor, path + [state]))
    return None

start = [[1,2,3],[4,0,5],[6,7,8]]
goal = [[1,2,3],[4,5,6],[7,8,0]]
solution = bfs(start, goal)
if solution:
    for step in solution:
        for row in step:
            print(row)
        print()
