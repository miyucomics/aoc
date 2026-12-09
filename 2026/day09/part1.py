# each direction is one bit so a shape is an OR of bits
up, down, left, right = 1, 2, 4, 8
mirror = {up: down, down: up, left: right, right: left}

# a tile's candidate set is a 7-bit mask, one bit per glyph
# bit i is set means that glyphs[i] is still a possibility for that tile
glyphs = "|-F7LJ#"
# connections for each glyph in the same order as the list above
glyph_needs = [
    up | down,
    left | right,
    down | right,
    down | left,
    up | right,
    up | left,
    0,
]

# some utilities to enable all possibilities except #
# and to get the bit to set for a given char
all_possibilities = 0b0111111
bit_lookup = {g: 1 << i for i, g in enumerate(glyphs)}


# returns a table of masks such that
# if my neighbor in the direction has the candidate mask given,
# which ones of my shapes can still be valid
# evaluated once and cached for all 128 possible masks
def precalculate(direction):
    table = [0] * 128

    for neighbor_mask in range(128):
        allowed = 0

        for i, mine in enumerate(glyph_needs):  # try each of our shapes
            needs = bool(mine & direction)  # does it connect towards?

            # for all possible shapes j that the neigbor can have,
            # shape i is okay if shape j on the neighbor agrees
            # either they both want to match, or they both don't
            if any(
                bool(glyph_needs[j] & mirror[direction]) == needs
                for j in range(7)
                if neighbor_mask >> j & 1
            ):
                allowed |= 1 << i

        table[neighbor_mask] = allowed

    return table


connects_up = precalculate(up)
connects_down = precalculate(down)
connects_left = precalculate(left)
connects_right = precalculate(right)

with open("input.txt") as file:
    grid = file.read().splitlines()
    height, width = len(grid), len(grid[0])
    padded_width = width + 2  # width with two more for the borders

# a flat 1d grid with a one-tile border of "#" opn each side
# no bounds checking needed
candidates = bytearray([bit_lookup["#"]]) * (padded_width * (height + 2))

# queue state, 0 = border (never process)
# 1 = interior and idle
# 2 = interior and already on the stack (prevents dups)
state = bytearray(len(candidates))

# work list of tiles to recheck
stack = []
for y, line in enumerate(grid):
    for x, char in enumerate(line):
        i = (y + 1) * padded_width + x + 1
        candidates[i] = all_possibilities if char == "." else bit_lookup[char]
        state[i] = 2
        stack.append(i)  # check every tile initially

# up, down, left, right in flat indexing
offsets = (-padded_width, padded_width, -1, 1)

while stack:
    i = stack.pop()
    state[i] = 1  # dequeue

    old = candidates[i]
    # intersect the current candidates with what the neighbors allow
    new = (
        old
        & connects_up[candidates[i - padded_width]]
        & connects_down[candidates[i + padded_width]]
        & connects_left[candidates[i - 1]]
        & connects_right[candidates[i + 1]]
    )

    # if we have lost candidates, queue up the neighbors to recheck themselves
    if new != old:
        candidates[i] = new
        for offset in offsets:
            j = i + offset
            if state[j] == 1:
                state[j] = 2
                stack.append(j)


# an extremely lazy way to count up costs
# masks with multiple possibilities are automatically zero
# otherwise lists costs in the same order as the glyphs list
costs = [0] * 128
for i, cost in enumerate((2, 3, 5, 7, 11, 13)):
    costs[1 << i] = cost

total = 0
for r in range(height):
    base = (r + 1) * padded_width + 1
    for c in range(width):
        total += costs[candidates[base + c]] * (1 + r + 1000 * c)

print(total)
