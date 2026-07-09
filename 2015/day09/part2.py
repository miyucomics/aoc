indices = {}
distances = {}

locations = 0
with open("input.txt") as file:
    for line in file.read().splitlines():
        a, _, b, _, distance = line.split(" ")

        if a not in indices:
            indices[a] = locations
            distances[locations] = {}
            locations += 1

        if b not in indices:
            indices[b] = locations
            distances[locations] = {}
            locations += 1

        distances[indices[a]][indices[b]] = int(distance)
        distances[indices[b]][indices[a]] = int(distance)

# cache[mask][i] is the longest distance
# to visit the locations in mask and finish at i
# infinity means not reached yet
data = [[-float("inf")] * locations for _ in range(1 << locations)]

# start at any location and visit no others, distance is 0
for i in range(locations):
    data[1 << i][i] = 0

for mask in range(1 << locations):
    for i in range(locations):
        if data[mask][i] == -float("inf"):
            continue

        # try visiting every unvisited location
        for j in range(locations):
            if mask & (1 << j):
                continue

            new = mask | (1 << j)
            data[new][j] = max(data[new][j], data[mask][i] + distances[i][j])

print(max(data[(1 << locations) - 1]))
