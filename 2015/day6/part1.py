import re

rows = [0] * 1000

instructions = []
with open("input.txt") as file:
    for line in file.read().splitlines():
        x1, y1, x2, y2 = map(int, re.findall(r"\d+", line))
        op = 2 if "toggle" in line else 0 if "turn on" in line else 1
        instructions.append((op, x1, y1, x2 + 1, y2 + 1))

# coordinate compression scheme
xs = sorted({val for _, x1, _, x2, _ in instructions for val in (x1, x2)})
ys = sorted({val for _, _, y1, _, y2 in instructions for val in (y1, y2)})
x_indices = {val: i for i, val in enumerate(xs)}
y_indices = {val: i for i, val in enumerate(ys)}

# a compressed cell within this grid covers the region
# [xs[i] to xs[i + 1]) by [ys[i] to ys[i + 1])
grid = [[False] * (len(xs) - 1) for _ in range(len(ys) - 1)]

for op, x1, y1, x2, y2 in instructions:
    for j in range(y_indices[y1], y_indices[y2]):
        row = grid[j]
        for i in range(x_indices[x1], x_indices[x2]):
            if op == 0:
                row[i] = True
            elif op == 1:
                row[i] = False
            else:
                row[i] = not row[i]

total = sum(
    (xs[i + 1] - xs[i]) * (ys[j + 1] - ys[j])
    for j in range(len(ys) - 1)
    for i in range(len(xs) - 1)
    if grid[j][i]
)
print(total)
