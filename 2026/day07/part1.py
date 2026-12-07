from functools import cache

locations = {}

with open("input.txt") as file:
    for line in file.read().splitlines():
        parts = line.split(" ")
        if parts[2] == "at":
            x, y = map(int, parts[3].split(","))
            locations[parts[0]] = (0, x, y)
        elif parts[2] == "between":
            locations[parts[0]] = (1, parts[3], parts[5])
        else:
            x, y = map(int, parts[2].split(","))
            locations[parts[0]] = (2, x, y, parts[4])


@cache
def resolve(place):
    data = locations[place]

    if data[0] == 0:
        return data[1:]

    if data[0] == 1:
        a = resolve(data[1])
        b = resolve(data[2])
        return ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)

    if data[0] == 2:
        reference = resolve(data[3])
        return (reference[0] + data[1], reference[1] + data[2])


shovel = resolve("SHOVEL")
print(f"{shovel[0]},{shovel[1]}")
