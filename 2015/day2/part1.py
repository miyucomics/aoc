answer = 0

with open("input.txt") as file:
    for line in file.read().splitlines():
        l, w, h = [int(x) for x in line.split("x")]
        answer += 2 * (l * w + w * h + l * h) + min(l * w, w * h, l * h)

print(answer)
