counts = {}

pos = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

with open("input.txt") as file:
    for char in file.read().strip():
        counts[char] = counts.get(char, 0) + 1

smallest_start = min(counts.keys(), key=lambda i: pos[i])
new_program = smallest_start * counts[smallest_start]
last = pos[smallest_start]
del counts[smallest_start]

while counts:
    smallest_start = max(counts.keys(), key=lambda i: (pos[i] - last) % 6)
    new_program += smallest_start * counts[smallest_start]
    last = pos[smallest_start]
    del counts[smallest_start]

position = 0
world = "roygbvroygbv"

for char in new_program:
    vision = world[(position + 1) % 6 :]
    position += vision.find(char) + 1

print(position)
