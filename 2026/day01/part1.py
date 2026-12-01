counts = {}

with open("input.txt") as file:
    for line in file:
        num = int(line)
        counts[num] = counts.get(num, 0) + 1

top = []
for num, count in counts.items():
    top.append((count, num))
    top.sort(reverse=True)
    del top[3:]

a, b, c = (num for _, num in top)
print(a * b * c)
