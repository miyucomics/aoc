from collections import deque

target_pos = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
lights = {}

with open("input.txt") as file:
    for line in file.read().splitlines():
        name, neighbors = line.split("-")
        name = int(name)

        if name not in lights:
            lights[name] = set()
        neighbors = set(map(int, neighbors.split(",")))
        lights[name] |= neighbors

        for neighbor in neighbors:
            if neighbor not in lights:
                lights[neighbor] = set()
            lights[neighbor].add(name)


def find_distances(start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()
        for neighbor in lights[current]:
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)

    return distances


corners = [name for name, neighbors in lights.items() if len(neighbors) == 2]

# pick a corner alpha and call it (0, 0)
# every other light's distance from alpha is simply x + y
alpha = corners[0]
dist_alpha = find_distances(alpha)

# pick a second corner beta and let that be at point (side length, 0)
# every other light's distance from beta is (side - x) + y
side = min(dist_alpha[corner] for corner in corners if corner != alpha)
beta = next(corner for corner in corners if dist_alpha[corner] == side)
dist_beta = find_distances(beta)

# solve together for
# x = (dA - dB + side) / 2
# y = (dA + dB - side) / 2
positions = {}
for n in lights:
    x = (dist_alpha[n] - dist_beta[n] + side) // 2
    y = (dist_alpha[n] + dist_beta[n] - side) // 2
    positions[n] = (x, y)

# a square has eight symmetries, all of which can be written
# as four numbers with a determinant -1 or 1 (as not to stretch the square)
# transforms are used as so:
# new_x = a * x + b * y
# new_y = c * x + d * y
# I've just handwritten all the ones that work
transforms = [
    (-1, 0, 0, -1),
    (-1, 0, 0, 1),
    (0, -1, -1, 0),
    (0, -1, 1, 0),
    (0, 1, -1, 0),
    (0, 1, 1, 0),
    (1, 0, 0, -1),
    (1, 0, 0, 1),
]


def apply(transform, point):
    a, b, c, d = transform
    return (a * point[0] + b * point[1], c * point[0] + d * point[1])


for transform in transforms:
    local = apply(transform, positions[1])
    translate = (target_pos[1][0] - local[0], target_pos[1][1] - local[1])

    corners_match = all(
        (
            apply(transform, positions[light])[0] + translate[0],
            apply(transform, positions[light])[1] + translate[1],
        )
        == target_pos[light]
        for light in target_pos
    )

    if corners_match:
        answer = apply(transform, positions[2026])
        print(f"{answer[0] + translate[0]},{answer[1] + translate[1]}")
        break
