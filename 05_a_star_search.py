# Name: Akash
# USN: 1BM24CS026
# Date: 27-10-2026

import heapq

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


def misplaced(state):
    return sum(a != 0 and a != b for a, b in zip(state, goal))

def manhattan(state):
    h = 0
    for i, tile in enumerate(state):
        if tile != 0:
            j = goal.index(tile)
            h += abs(i//3 - j//3) + abs(i%3 - j%3)
    return h

def astar(heuristic):
    queue = [(heuristic(start), 0, start, [start])]
    visited = set()
    while queue:
        f, g, state, path = heapq.heappop(queue)
        if state == goal:
            return path
        if state in visited:
            continue
        visited.add(state)
        for child in children(state):
            if child not in visited:
                new_g = g + 1
                new_f = new_g + heuristic(child)
                heapq.heappush(queue, (new_f, new_g, child,
                                       path + [child]))
    return None

for name, h in [('Misplaced Tiles', misplaced),
                ('Manhattan Distance', manhattan)]:
    print(name)
    path = astar(h)
    if path is None:
        print('No solution')
        continue
    for g, state in enumerate(path):
        print('g =', g, 'h =', h(state), 'f =', g+h(state))
        for i in range(0, 9, 3):
            print(*state[i:i+3])
    print('Total moves:', len(path)-1)
