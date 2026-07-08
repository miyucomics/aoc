total = 0

with open("input.txt") as file:
    for line in file.read().splitlines():
        total -= len(line) - 2

        i = 0
        while i < len(line):
            total += 1
            if line[i] in '"\\':
                total += 1
            i += 1

print(total)
