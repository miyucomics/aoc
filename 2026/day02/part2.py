counts = {}

with open("input.txt") as file:
    for char in file.read().strip():
        counts[char] = counts.get(char, 0) + 1

total = 0
current = 0
order = "roygbv"

while counts:
    # pick the remaining color that is furthest ahead of our current position
    best = max(counts, key=lambda i: (order.index(i) - current) % 6 or 6)
    total += (order.index(best) - current) % 6 or 6  # first move to it
    total += 6 * (counts[best] - 1)  # then do the remaining laps, 6 each
    current = order.index(best)
    del counts[best]

print(total)
