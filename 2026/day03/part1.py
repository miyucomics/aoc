data = []

with open("input.txt") as file:
    data = file.read().strip()
    width = data.find("\n")
    data = data.replace("\n", "")
    height = len(data) // width


def query(x, y):
    if x < 0 or x >= width:
        return False
    if y < 0 or y >= height:
        return False
    return data[y * width + x] == "#"


squares = 0

for x in range(width):
    for y1 in range(height):
        if not query(x, y1):
            continue
        for y2 in range(y1 + 1, height):
            if not query(x, y2):
                continue
            side_length = y2 - y1
            if query(x + side_length, y1) and query(x + side_length, y2):
                squares += 1

print(squares)
