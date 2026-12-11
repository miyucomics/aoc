INF = float("inf")  # stand-in for "no bound" on one side of a condition


def clip_intervals(intervals, lo, hi):
    out = []
    for a, b in intervals:
        a2, b2 = max(a, lo), min(b, hi)
        if a2 <= b2:  # make sure it's non-empty
            out.append((a2, b2))
    return out


# sort and merge intervals that overlap or touch
# (1, 5) and (6, 9) become (1, 9)
def merge_intervals(intervals):
    intervals = sorted(intervals)
    out = []
    for a, b in intervals:
        if out and a <= out[-1][1] + 1:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out


# given a set of values after an instruction's arithmetic, get the set before
# ignores conditions
# add: after = before + x, before = after - x
# sub: after = x - before, before = x - after, flips max and min
def undo_operation(intervals, kind, x):
    if kind == "add":
        return [(a - x, b - x) for a, b in intervals]
    else:
        return [(x - b, x - a) for a, b in intervals]


with open("input.txt") as file:
    program = []
    for line in file.read().splitlines():
        parts = line.split()
        if parts[2] == "acc":
            operation, x = "add", int(parts[4])
        else:
            operation, x = "sub", int(parts[2])

        if "if" in parts:
            i = parts.index("if")
            comparator, threshold = parts[i + 2], int(parts[i + 3])
        else:
            comparator, threshold = None, None

        program.append((operation, x, comparator, threshold))

intervals = [(2026, 2026)]

# undo from the last line to the first
for operation, x, comparator, threshold in reversed(program):
    # if the condition did run, what would the before values have looked like
    before = undo_operation(intervals, operation, x)

    # no condition, it always runs so those are the new intervals
    if comparator is None:
        intervals = before
    else:
        # figure out the thresholds for passing and failing
        if comparator == "<":
            pass_lo, pass_hi = -INF, threshold - 1
            fail_lo, fail_hi = threshold, INF
        else:
            pass_lo, pass_hi = threshold + 1, INF
            fail_lo, fail_hi = -INF, threshold

        # two possibilities:

        # - the condition passed and it ended in intervals after math
        #   this means all of the before intervals were in the success category
        # do both and merge them
        from_pass = clip_intervals(before, pass_lo, pass_hi)

        # - the condition failed and it was already in intervals
        #   this means all of the before intervals were in the fail category
        from_fail = clip_intervals(intervals, fail_lo, fail_hi)

        intervals = from_pass + from_fail

    # tidy up after every instruction
    intervals = merge_intervals(intervals)

print(sum(hi - lo + 1 for lo, hi in intervals))
