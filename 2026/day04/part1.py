def attempt_length(line, length):
    requirements = [None] * length

    for i, char in enumerate(line):
        j = i % length
        if requirements[j] is None and char != "?":
            requirements[j] = char

    for i, char in enumerate(line):
        j = i % length
        if char == "?":
            continue
        if requirements[j] != char:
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
