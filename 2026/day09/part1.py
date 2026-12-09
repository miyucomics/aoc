SHAPES = {
    "|": {"U", "D"},
    "-": {"L", "R"},
    "F": {"D", "R"},
    "7": {"D", "L"},
    "L": {"U", "R"},
    "J": {"U", "L"},
    "#": set(),
}
DIRECTIONS = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
OPPOSITE = {"U": "D", "D": "U", "L": "R", "R": "L"}
COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


with open("input.txt") as file:
    grid = file.read().splitlines()
    height, width = len(grid), len(grid[0])

candidates = {}
for y in range(height):
    for x in range(width):
        char = grid[y][x]
        candidates[(y, x)] = set("|-F7LJ") if char == "." else {char}

changed = True
while changed:
    changed = False

    for (y, x), choices in candidates.items():
        for choice in list(choices):
            ok = True

            for direction, (dx, dy) in DIRECTIONS.items():
                neighbor = candidates.get((y + dx, x + dy), {"#"})
                # to set this shape, what needs are there
                needs = direction in SHAPES[choice]

                # is it possible for the neighbor to still be consistent
                # if we make this choice?
                if not any(
                    (OPPOSITE[direction] in SHAPES[possible]) == needs
                    for possible in neighbor
                ):
                    ok = False
                    break

            if not ok:
                choices.remove(choice)
                changed = True


total = 0

for (y, x), choices in candidates.items():
    if len(choices) == 1:
        choice = next(iter(choices))
        total += COST.get(choice, 0) * (1 + y + 1000 * x)

print(total)
