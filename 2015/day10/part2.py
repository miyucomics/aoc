with open("input.txt") as file:
    buffer = file.read().strip()

for _ in range(50):
    new_buffer = []
    i = 0

    while i < len(buffer):
        digit = buffer[i]
        count = 0

        while i < len(buffer) and buffer[i] == digit:
            count += 1
            i += 1

        new_buffer.append(str(count))
        new_buffer.append(digit)

    buffer = "".join(new_buffer)

print(len(buffer))
