loopable = []

with open("input.txt") as file:
    for y, line in enumerate(file.read().splitlines()):
        for x, char in enumerate(line):
            if char == "#":
                loopable.append((x, y))

exists = set(loopable)

answer = 0

for i in range(len(loopable)):
    ax, ay = loopable[i]
    for j in range(i + 1, len(loopable)):
        bx, by = loopable[j]

        # rotated deltas
        sx = ay - by
        sy = bx - ax

        if (ax + sx, ay + sy) in exists and (bx + sx, by + sy) in exists:
            answer += 1

# consider the list a=(0,0), b=(1,0), c=(0,1), d=(1,1)
# a,b works to find the others, the top edge
# b,d works to find the others, the right edge
# a,b turns into moving down from a and b
# b,d turns into moving left from b and d
# since we have two solutions per square, we just divide by two
print(answer // 2)
