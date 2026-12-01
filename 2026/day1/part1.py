counts = {}

with open("input.txt") as file:
    for line in file.read().splitlines():
        num = int(line)
        if num not in counts:
            counts[num] = 0
        counts[num] += 1

most = sorted(counts.keys(), key=lambda x: counts[x], reverse=True)[:3]
print(most[0] * most[1] * most[2])
