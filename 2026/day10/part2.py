from collections import deque

with open("input.txt") as file:
    grids = file.read().strip().split("\n\n")
    widths = [grid.index("\n") for grid in grids]
    grids = [grid.replace("\n", "") for grid in grids]


def bfs(start, successor, success):
    seen = {start}
    queue = deque([(start, 0)])

    while queue:
        state, cost = queue.popleft()

        for nxt in successor(state):
            if nxt in seen:
                continue
            if success(nxt):
                return cost + 1
            seen.add(nxt)
            queue.append((nxt, cost + 1))

    return None


def precalculate_moves(width, grid):
    moves = []
    for offset in (-1, 1, -width, width):
        table = [
            loc if char == "#" or grid[loc + offset] == "#" else loc + offset
            for loc, char in enumerate(grid)
        ]
        moves.append(table)
    return moves


answer = 1
for width, grid in zip(widths, grids):
    initial = frozenset(loc for loc, char in enumerate(grid) if char == "@")
    cache = precalculate_moves(width, grid)
    answer *= bfs(
        initial,
        lambda robots: [frozenset(move[r] for r in robots) for move in cache],
        lambda robots: all(grid[loc] == "S" for loc in robots),
    )

print(answer)
