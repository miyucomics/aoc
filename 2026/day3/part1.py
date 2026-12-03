loopable = {}
exists = set()

with open("input.txt") as file:
    for y, line in enumerate(file.read().splitlines()):
        for x, char in enumerate(line):
            if char == "#":
                if y not in loopable:
                    loopable[y] = []
                loopable[y].append(x)
                exists.add((x, y))

squares = 0

for y, xs in loopable.items():
    for i in range(len(xs)):
        for j in range(i + 1, len(xs)):
            side = xs[j] - xs[i]
            if (xs[i], y + side) in exists and (xs[j], y + side) in exists:
                squares += 1

print(squares)
