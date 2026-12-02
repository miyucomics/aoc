with open("input.txt") as file:
    program = file.read().strip()

# red last so index is distance from red - 1
order = "oygbvr"
furthest = min(order.index(color) for color in program)

# the best arrangement visits colors in the order r, v, b, g, y, o
# i.e. it always jumps to the furthest color ahead and uses every copy
# if n is program length and k is distinct colors
# - repeats of a color is 6 steps each, so 6 * (n - k)
# - the first move goes from red to the highest index color
# - each of the k - 1 color changes costs 6 - the index drop
#   the drops telescope to h - l where l is the lowest index number
# adding it all up, k and the highest index cancel to leave
# 6n - 6 + l

# easy to miss, furthest is distance from red-1, so lowest index is furthest+1
# 1 - 6 simplifies to -5
print(6 * len(program) + furthest - 5)
