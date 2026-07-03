unique = set()

cursor = 0
directions = {
    ">": 1,
    "<": -1,
    "^": -1j,
    "v": 1j,
}

with open("input.txt") as file:
    for char in file.read().strip():
        cursor += directions[char]
        unique.add(cursor)

print(len(unique))
