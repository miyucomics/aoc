counts = {}

with open("input.txt") as file:
    for line in file.read().splitlines():
        num = int(line)
        if num not in counts:
            counts[num] = 0
        counts[num] += 1

least = sorted(counts.keys(), key=lambda x: counts[x])[:3]
print(least[0] * least[1] * least[2])
