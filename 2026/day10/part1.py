from heapq import heappush, heappop
from itertools import count

with open("input.txt") as file:
    grids = file.read().strip().split("\n\n")
    widths = [grid.index("\n") for grid in grids]
    grids = [grid.replace("\n", "") for grid in grids]


def dijkstra(start, successor, success):
    index = count()
    frontier = [(0, next(index), start)]
    best = {start: 0}

    while frontier:
        cost, _, state = heappop(frontier)
        if cost > best[state]:
            continue

        if success(state):
            return cost

        for nxt in successor(state):
            new_cost = cost + 1
            if new_cost < best.get(nxt, float("inf")):
                best[nxt] = new_cost
                heappush(frontier, (new_cost, next(index), nxt))

    return None


def robot_successor(loc, width, grid):
    new_results = []
    for offset in [-1, 1, -width, width]:
        if grid[loc + offset] != "#":
            new_results.append(loc + offset)
    return new_results


answer = 1
for width, grid in zip(widths, grids):
    answer *= sum(
        dijkstra(
            robot,
            lambda loc: robot_successor(loc, width, grid),
            lambda loc: grid[loc] == "S",
        )
        for robot in [loc for loc, char in enumerate(grid) if char == "@"]
    )

print(answer)
