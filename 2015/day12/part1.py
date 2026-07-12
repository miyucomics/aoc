answer = 0

with open("input.txt") as file:
    buffer = ""
    for char in file.read().strip() + " ":
        if char.isdigit():
            buffer += char
            continue

        if buffer not in ("", "-"):
            answer += int(buffer)

        buffer = "-" if char == "-" else ""

print(answer)
