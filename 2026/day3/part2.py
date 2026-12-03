points_list = []
points_set = set()

with open("input.txt") as file:
    for y, line in enumerate(file.read().splitlines()):
        for x, char in enumerate(line):
            if char == ".":
                continue
            points_set.add(x + y * 1j)
            points_list.append(x + y * 1j)

answer = 0

for i in range(len(points_list)):
    for j in range(i + 1, len(points_list)):
        a = points_list[i]
        b = points_list[j]
        side_edge = (b - a) * 1j
        if a + side_edge in points_set and b + side_edge in points_set:
            answer += 1

print(answer // 2)
