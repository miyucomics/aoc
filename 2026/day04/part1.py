def attempt_length(line, length):
    for i in range(length):
        if len(set(line[i::length]) - {"?"}) > 1:
            return False
    return True


total = 0

with open("input.txt") as file:
    for line in file.read().splitlines():
        for length in range(1, len(line) + 1):
            if attempt_length(line, length):
                total += length
                break

print(total)
