from collections import deque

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


# returns a path between two points
# my input is less than 50x50 so this should be reasonable
def find_path(a, b):
    queue = deque(map(lambda x: (x, ()), lights[a]))
    seen = set()

    while queue:
        new = queue.popleft()
        seen.add(new[0])

        if new[0] == b:
            path = new[1]
            return path

        for neighbor in lights[new[0]]:
            if neighbor not in seen:
                queue.append((neighbor, new[1] + tuple([new[0]])))

    assert False


# must have four corners
corners = [name for name, neighbors in lights.items() if len(neighbors) == 2]

# find the two closest corners and get their mid points
primary_corner = corners[0]
paths = [(corner, find_path(primary_corner, corner)) for corner in corners[1:]]

furthest_corner = max(paths, key=lambda x: len(x[1]))
paths.remove(furthest_corner)

near_middle = paths[0][1]
near_middle = near_middle[len(near_middle) // 2]

far_middle = find_path(paths[1][0], furthest_corner[0])
far_middle = far_middle[len(far_middle) // 2]

middle = find_path(near_middle, far_middle)
middle = middle[len(middle) // 2]
print(middle)
