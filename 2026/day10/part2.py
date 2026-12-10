from collections import deque
from heapq import heappush, heappop

INF = float("inf")

with open("input.txt") as file:
    grids = file.read().strip().split("\n\n")
    widths = [grid.index("\n") for grid in grids]
    grids = [grid.replace("\n", "") for grid in grids]


def precalculate_moves(width, grid):
    moves = []
    for offset in (-1, 1, -width, width):
        table = [
            loc if char == "#" or grid[loc + offset] == "#" else loc + offset
            for loc, char in enumerate(grid)
        ]
        moves.append(table)
    return moves


def distances_to_shelter(grid, cache):
    queue = deque()
    dist = [INF] * len(grid)

    for loc, char in enumerate(grid):
        if char == "S":
            dist[loc] = 0
            queue.append(loc)

    while queue:
        loc = queue.popleft()
        for move in cache:
            nxt = move[loc]
            if dist[nxt] == INF:
                dist[nxt] = dist[loc] + 1
                queue.append(nxt)

    return dist


def solve(width, grid):
    cache = precalculate_moves(width, grid)
    distances = distances_to_shelter(grid, cache)

    initial = tuple(loc for loc, char in enumerate(grid) if char == "@")
    heap = [(max(distances[robot] for robot in initial), 0, initial)]
    best = {initial: 0}

    while heap:
        _, cost, state = heappop(heap)

        # stale
        if cost > best[state]:
            continue

        if all(grid[r] == "S" for r in state):
            return cost

        for move in cache:
            nxt = tuple(move[r] for r in state)
            new_cost = cost + 1
            if new_cost < best.get(nxt, INF):
                best[nxt] = new_cost
                # distance to shelter, sort based on the closest
                furthest = new_cost + max(distances[r] for r in nxt)
                heappush(heap, (furthest, new_cost, nxt))

    return None


answer = 1
for width, grid in zip(widths, grids):
    answer *= solve(width, grid)

print(answer)
