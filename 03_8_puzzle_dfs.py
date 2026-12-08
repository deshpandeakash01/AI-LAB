# Name: Akash
# USN: 1BM24CS026
# Date: 6-10-2026

start = (1, 2, 3, 0, 4, 6, 7, 5, 8)
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def children(state):
    pos = state.index(0)
    r, c = divmod(pos, 3)
    for dr, dc in [(-1,0), (1,0), (0,-1), (0,1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            j = nr * 3 + nc
            child = list(state)
            child[pos], child[j] = child[j], child[pos]
            yield tuple(child)

def show(path):
    if path is None:
        print('No solution found')
        return
    for depth, state in enumerate(path):
        print('Depth:', depth)
        for i in range(0, 9, 3):
            print(*state[i:i+3])
    print('Total moves:', len(path) - 1)

def dfs(max_depth=12):
    stack = [(start, [start])]
    visited = {}
    while stack:
        state, path = stack.pop()
        depth = len(path) - 1
        if state == goal:
            return path
        if visited.get(state, float('inf')) <= depth:
            continue
        visited[state] = depth
        if depth < max_depth:
            for child in children(state):
                if child not in path:
                    stack.append((child, path + [child]))
    return None

print('Depth First Search')
show(dfs())
