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
    padded_width = width + 2
    padded_cell_count = padded_width * (height + 2)

initial_cand = bytearray([bit_lookup["#"]]) * padded_cell_count
interior_mask = bytearray(padded_cell_count)  # 1 for real cells, 0 for borders
non_obstacle_cells = 0
for y, line in enumerate(grid):
    for x, ch in enumerate(line):
        i = (y + 1) * padded_width + x + 1
        initial_cand[i] = all_possibilities if ch == "." else bit_lookup[ch]
        non_obstacle_cells += ch != "#"
        interior_mask[i] = 1

dir_offsets = {up: -padded_width, down: padded_width, left: -1, right: 1}
offsets = tuple(dir_offsets.values())

SETTLED = 16

# at the start, every cell is its own one-cell chain
# find(parent, i) returns the chain's root, a label for the chain i belongs to
# size[root] is the number of cells in that chain
# edges[i] is a byte per cell with two uses:
# - the bits up, down, left, right = this edge already merged into union-find
# - the bit SETTLED (16) = processed this cell's shape
# SETTLED is separate from the earlier bits to stop it from being settled twice


def find(parent, a):
    while parent[a] != a:
        # big optimization #1: path compression
        parent[a] = parent[parent[a]]
        a = parent[a]
    return a


# called with cell i has been narrowed down to one possibility
# records its connections in the union-find
# if this creates a loop that does not contain every trace,
# return false, true otherwise
def settle(i, bit, edges, parent, size):
    edges[i] |= SETTLED

    need = glyph_needs[bit.bit_length() - 1]
    for direction, offset in dir_offsets.items():
        # edge not yet recorded by the neighbor
        if need & direction and not edges[i] & direction:
            # mark the edge on both sides
            j = i + offset
            edges[i] |= direction
            edges[j] |= mirror[direction]

            root_a, root_b = find(parent, i), find(parent, j)
            if root_a == root_b:  # we have made a loop
                if size[root_a] != non_obstacle_cells:  # premature closed loop
                    return False
            else:
                # big optimization #2: union by size
                if size[root_a] < size[root_b]:
                    root_a, root_b = root_b, root_a
                parent[root_b] = root_a
                size[root_a] += size[root_b]

    return True


# mostly ripped from part 1 with minor changes
def propagate(cand, edges, parent, size, stack):
    # queued prevents repeat queuing
    queued = bytearray(padded_cell_count)
    for i in stack:
        queued[i] = 1

    while stack:
        i = stack.pop()
        queued[i] = 0

        old = cand[i]
        # intersect the current candidates with what the neighbors allow
        new = (
            old
            & connects_up[cand[i - padded_width]]
            & connects_down[cand[i + padded_width]]
            & connects_left[cand[i - 1]]
            & connects_right[cand[i + 1]]
        )

        # no shape fits, dead end
        if new == 0:
            return False

        # if we have lost candidates, the neighors might too
        if new != old:
            cand[i] = new
            for offset in offsets:
                j = i + offset
                if interior_mask[j] and not queued[j]:
                    stack.append(j)
                    queued[j] = 1

        # new & (new - 1) = 0 when new has a single bit, i.e. is fully decided
        # if we have not settled it yet, do so
        if not new & (new - 1) and not edges[i] & SETTLED:
            if not settle(i, new, edges, parent, size):
                return False  # premature loop, dead end

    return True


POP_LOOKUP = bytes(bin(m).count("1") for m in range(256))


def solve(cand, edges, parent, size, stack):
    # contradiction already
    if not propagate(cand, edges, parent, size, stack):
        return

    # C-speed popcount of every cell
    # to find the most constrained undecided cell
    # i.e. 2, 3, ..., possibilities for what it is
    pop = cand.translate(POP_LOOKUP)
    for possibilities in range(2, 8):
        i = pop.find(possibilities)
        if i != -1:
            break
    else:
        # this is it, no premature loops, every cell determined
        costs = [0] * 128
        for i, cost in enumerate((2, 3, 5, 7, 11, 13)):
            costs[1 << i] = cost

        total = 0
        for r in range(height):
            base = (r + 1) * padded_width + 1
            for c in range(width):
                total += costs[cand[base + c]] * (1 + r + 1000 * c)

        print(total)
        exit()

    mask = cand[i]
    touching = [i] + [i + o for o in offsets if interior_mask[i + o]]
    for trial_glyph in range(7):
        if mask >> trial_glyph & 1:
            new_cand, new_edges = bytearray(cand), bytearray(edges)
            new_parent, new_size = parent[:], size[:]
            new_cand[i] = 1 << trial_glyph
            solve(new_cand, new_edges, new_parent, new_size, list(touching))


solve(
    initial_cand,
    bytearray(padded_cell_count),
    list(range(padded_cell_count)),
    [1] * padded_cell_count,
    [i for i in range(padded_cell_count) if interior_mask[i]],
)
