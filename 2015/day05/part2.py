answer = 0

with open("input.txt") as file:
    for line in file.read().splitlines():
        first_seen = {}
        repeated_pair = False
        repeated_letter = False

        for i in range(len(line) - 1):
            pair = line[i] + line[i + 1]
            if pair in first_seen:
                if i - first_seen[pair] >= 2:
                    repeated_pair = True
            else:
                first_seen[pair] = i

            if i + 2 < len(line) and line[i] == line[i + 2]:
                repeated_letter = True

        if repeated_pair and repeated_letter:
            answer += 1

print(answer)
