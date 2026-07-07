from functools import cache

froms = {}

with open("input.txt") as file:
    for line in file.read().splitlines():
        data, destination = line.split(" -> ")
        if " " not in data:
            froms[destination] = int(data) if data.isdigit() else ("SET", data)
            continue

        tokens = data.split()

        if tokens[0] == "NOT":
            froms[destination] = ("NOT", tokens[1])
            continue

        if tokens[1] == "AND":
            froms[destination] = ("AND", tokens[0], tokens[2])
            continue

        if tokens[1] == "OR":
            froms[destination] = ("OR", tokens[0], tokens[2])
            continue

        if tokens[1] == "LSHIFT":
            froms[destination] = ("LSHIFT", tokens[0], int(tokens[2]))
            continue

        if tokens[1] == "RSHIFT":
            froms[destination] = ("RSHIFT", tokens[0], int(tokens[2]))
            continue


@cache
def resolve(wire):
    if wire.isdigit():
        return int(wire)

    data = froms[wire]
    if type(data) is int:
        return data

    operation = data[0]
    if operation == "SET":
        return resolve(data[1])
    if operation == "NOT":
        return ~resolve(data[1]) & 0xFFFF
    if operation == "AND":
        return resolve(data[1]) & resolve(data[2])
    if operation == "OR":
        return resolve(data[1]) | resolve(data[2])
    if operation == "LSHIFT":
        return (resolve(data[1]) << data[2]) & 0xFFFF
    if operation == "RSHIFT":
        return resolve(data[1]) >> data[2]


froms["b"] = resolve("a")
resolve.cache_clear()
print(resolve("a"))
