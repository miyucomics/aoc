unique = set()

santa = 0
robo = 0
directions = {
    ">": 1,
    "<": -1,
    "^": -1j,
    "v": 1j,
}

with open("input.txt") as file:
    for i, char in enumerate(file.read().strip()):
        if i % 2 == 0:
            santa += directions[char]
            unique.add(santa)
        else:
            robo += directions[char]
            unique.add(robo)

print(len(unique))
