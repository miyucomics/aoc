total = 0

with open("input.txt") as file:
    for line in file.read().splitlines():
        total += len(line)

        i = 1
        while i < len(line) - 1:
            total -= 1
            if line[i] == "\\":
                i += 3 if line[i + 1] == "x" else 1
            i += 1

print(total)
