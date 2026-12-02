position = 0
world = "roygbvroygbv"

with open("input.txt") as file:
    for char in file.read().strip():
        vision = world[(position + 1) % 6 :]
        position += vision.find(char) + 1

print(position)
