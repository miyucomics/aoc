acc = 2026

with open("input.txt") as file:
    for line in file.read().splitlines():
        parts = line.split()

        if "if" in parts:
            i = parts.index("if")
            comparator, threshold = parts[i + 2], int(parts[i + 3])
            if comparator == "<" and not acc < threshold:
                continue
            if comparator == ">" and not acc > threshold:
                continue

        if parts[2] == "acc":
            acc = acc + int(parts[4])
        else:
            acc = int(parts[2]) - acc

print(acc)
