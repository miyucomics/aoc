total = 0

with open("input.txt") as file:
    for line in file.read().splitlines():
        total += 2 - len(line) + sum(2 if c in '"\\' else 1 for c in line)
        # add 2 because of the outer quotes
        # escaped chars count for two

print(total)
