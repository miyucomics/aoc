total = 0
current = 0
order = "roygbv"

with open("input.txt") as file:
    for char in file.read().strip():
        new_color = order.index(char)
        # if we move zero spaces, move 6 instead
        total += (new_color - current) % 6 or 6
        current = new_color

print(total)
