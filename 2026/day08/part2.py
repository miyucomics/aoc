from math import isqrt

with open("input.txt") as file:
    parts = [line.split(": ")[1] for line in file.read().splitlines()]
    seed, start, length = parts[0], int(parts[1]), int(parts[2])
    start += 100000000000000

# simulate the small prefix directly, until slices are no longer truncated
# strings grow by step+1 per step while the required length only grows by 2
# call it the primer, our new seed, which lets lets us skip the messy parts
step = 0
primer = seed
while 2 * step + 1 > len(primer):
    primer += primer[step : 2 * step + 1][::-1]
    step += 1

# from here on, every block is full length and we can use closed-form math
first_full_block = step  # first block index that is not simulated
primer_length = len(primer)  # S, length of the primer, not the original seed
# triangular number for the blocks we already simulated, to subtract
simulated_blocks_total = first_full_block * (first_full_block + 1) // 2


def char_at(index):
    # every appended character is a copy of an earlier character
    # so we follow the path backwards until we land in the primer
    while index >= primer_length:
        # how far into the generated region we are
        # shifted by the simulated blocks
        # so we can compare to block_index*(block_index+1)/2
        offset = index - primer_length + simulated_blocks_total

        # find the block containing the index,
        # the largest k with k(k+1)/2 <= offset
        # just use the quadratic formula to solve k^2 + k - 2T <= 0
        block_index = (isqrt(8 * offset + 1) - 1) // 2

        # where that block starts and our position within it
        block_start = (
            primer_length
            + block_index * (block_index + 1) // 2
            - simulated_blocks_total
        )
        offset_in_block = index - block_start

        # the block is a reversed slice, so this position was copied from
        # string[2 * block_index - offset_in_block]
        index = 2 * block_index - offset_in_block

    return primer[index]


print("".join(char_at(i) for i in range(start - 1, start + length - 1)))
