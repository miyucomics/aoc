import re

rows = [0] * 1000

for line in open("input.txt"):
    x1, y1, x2, y2 = map(int, re.findall(r"\d+", line))
    mask = ((1 << (x2 - x1 + 1)) - 1) << x1

    for y in range(y1, y2 + 1):
        if "toggle" in line:
            rows[y] ^= mask
        elif "on" in line:
            rows[y] |= mask
        else:
            rows[y] &= ~mask

print(sum(row.bit_count() for row in rows))
