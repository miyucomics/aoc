from collections import defaultdict, deque
from heapq import heappop, heappush

left = 0
right = 1
top = 2
bottom = 3

recursive, mundane = {}, {}
with open("input.txt") as file:
    blocks, current = [], None
    for line in file.read().splitlines():
        if line.startswith("Room"):
            current = [line[6], []]
            blocks.append(current)
        elif line.strip() and current:
            current[1].append(line)

for name, grid in blocks:
    n = len(grid) // 2
    recursive[name] = grid[:n]
    mundane[name] = grid[n:]

width = len(next(iter(mundane.values())))
middle = width // 2
doors = {
    left: (middle, 0),
    right: (middle, width - 1),
    top: (0, middle),
    bottom: (width - 1, middle),
}


def generate_base_summary(mundane):
    summary = defaultdict(dict)

    for side, start in doors.items():
        distance = {start: 0}
        queue = deque([start])

        while queue:
            x, y = queue.popleft()
            for dx, dy in ((0, 1), (1, 0), (0, -1), (-1, 0)):
                nxt = (x + dx, y + dy)
                if (
                    0 <= nxt[0] < width
                    and 0 <= nxt[1] < width
                    and mundane[nxt[0]][nxt[1]] == "."
                    and nxt not in distance
                ):
                    distance[nxt] = distance[(x, y)] + 1
                    queue.append(nxt)

        if start not in distance:
            continue

        for new_side, new_position in doors.items():
            if new_side != side and new_position in distance:
                summary[(side, 0)][(new_side, 0)] = distance[new_position]

    return summary


# build the summary of a parent block from the summary of its 25 children
def build_up(recursive, summaries, doors_on_side):
    # nodes in this graph are effectively doors
    # they take the form of (y, x, side, index of door along that side)
    # index counts left to right for horizontal and top to bottom for vertical
    # just copy the index over when traveling room to room
    nodes = set()
    # edges[node] = list of (neighbor nodes, cost)
    edges = defaultdict(list)

    # add edges for internal movement within a child room
    for y in range(width):
        for x in range(width):
            for (side_a, index_a), to in summaries[recursive[y][x]].items():
                for (side_b, index_b), distance in to.items():
                    a, b = (y, x, side_a, index_a), (y, x, side_b, index_b)
                    edges[a].append((b, distance))
                    nodes.add(a)
                    nodes.add(b)

    # add edges for movement between rooms
    # only generate on the right and bottom, mirror fills other side
    for node in nodes:
        y, x, side, index = node
        if side == right and x < width - 1:
            new = (y, x + 1, left, index)
        elif side == bottom and y < width - 1:
            new = (y + 1, x, top, index)
        else:
            continue
        if new in nodes:
            edges[node].append((new, 1))
            edges[new].append((node, 1))

    # map outermost doors onto (side, index in the greater structure)
    outside = {}
    for y, x, side, index in nodes:
        if side == left and x == 0:
            outside[(y, x, side, index)] = (left, y * doors_on_side + index)
        elif side == right and x == width - 1:
            outside[(y, x, side, index)] = (right, y * doors_on_side + index)
        elif side == top and y == 0:
            outside[(y, x, side, index)] = (top, x * doors_on_side + index)
        elif side == bottom and y == width - 1:
            outside[(y, x, side, index)] = (bottom, x * doors_on_side + index)

    output = defaultdict(dict)

    # dijkstra's algorithm
    for outer_door, new_coord in outside.items():
        distances = {outer_door: 0}
        queue = [(0, outer_door)]
        while queue:
            distance, node = heappop(queue)
            if distance > distances[node]:
                continue
            for nxt, cost in edges.get(node, ()):
                new_cost = distance + cost
                if new_cost < distances.get(nxt, float("inf")):
                    distances[nxt] = new_cost
                    heappush(queue, (new_cost, nxt))

        for node, distance in distances.items():
            if node != outer_door and node in outside:
                output[new_coord][outside[node]] = distance

    return output


doors_on_side = 1
summaries = {room: generate_base_summary(mundane[room]) for room in recursive}
for _ in range(1, 10):
    summaries = {
        room: build_up(recursive[room], summaries, doors_on_side) for room in recursive
    }
    doors_on_side *= width

print(
    min(
        distance
        for (from_side, _), to in summaries["T"].items()
        if from_side == left
        for (to_side, _), distance in to.items()
        if to_side == right
    )
)
