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
all_distances = [find_distances(corner) for corner in corners]
print(min(lights, key=lambda x: max(dist[x] for dist in all_distances)))
