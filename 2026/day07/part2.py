from fractions import Fraction
from functools import cache

# each equation is stored as ({"A": 2, "B": -1}, (5, 10))
# this means 2A - B = (5, 10)
equations = []


def add(terms, rx, ry):
    coeffs = {name: Fraction(coeff) for name, coeff in terms if coeff != 0}
    equations.append((coeffs, (Fraction(rx), Fraction(ry))))


with open("input.txt") as file:
    for line in file.read().splitlines():
        parts = line.split()
        if parts[2] == "at":
            # "A is at x,y" ->  A = (x, y)
            x, y = map(int, parts[3].split(","))
            add([(parts[0], 1)], x, y)
        elif parts[2] == "between":
            # "A is between B and C" -> A = (B + C) / 2 -> 2A - B - C = 0
            add([(parts[0], 2), (parts[3], -1), (parts[5], -1)], 0, 0)
        else:
            # "A is dx,dy from R" -> A = R + (dx, dy) -> A - R = (dx, dy)
            dx, dy = map(int, parts[2].split(","))
            add([(parts[0], 1), (parts[4], -1)], dx, dy)

# every entry in pivots stores a point we can express using other points
# if A + 2B - C = (5, 10), then pivots["A"] = ({B: 2, C: -1}, (5, 10))
# the point A is left out because its coefficient is always one
pivots = {}


def simplify_equation(coefficients, rhs):
    copy = dict(coefficients)

    rx, ry = rhs
    while True:
        to_replace = next((point for point in copy if point in pivots), None)
        if to_replace is None:
            return copy, (rx, ry)  # fully reduced

        # get the coefficient of the point we are replacing
        point_coefficient = copy.pop(to_replace)
        other_coefficients, (known_x, known_y) = pivots[to_replace]

        # replace the point with its known equation
        # if A = (5, 10) - 2B
        # and our current equation contains 3A,
        # 3A becomes 3(5, 10) - 6B
        for other_point, coeff in other_coefficients.items():
            new = copy.get(other_point, 0) - point_coefficient * coeff
            if new == 0:
                copy.pop(other_point, None)  # cancelled completely
            else:
                copy[other_point] = new

        rx -= point_coefficient * known_x
        ry -= point_coefficient * known_y


for coeffs, rhs in equations:
    coeffs, (rx, ry) = simplify_equation(coeffs, rhs)

    # somehow we have managed to say (x, y) = (0, 0) when x or y is not 0
    if not coeffs and (rx != 0 or ry != 0):
        raise ValueError("logic error")

    # we have a new equation containing at least one undefined point
    # choose one and make its coefficient 1.
    coeff = next(iter(coeffs))
    leading = coeffs.pop(coeff)
    pivots[coeff] = (
        {name: value / leading for name, value in coeffs.items()},
        (rx / leading, ry / leading),
    )


# not every point has a known position
# some points are free variables that we don't know enough to calculate
# we will track them symbolically as (fixed_x, fixed_y, {unknown: coefficient})
# X = (5, 10) + 2A - 3B would be stored as (5, 10, {"A": 2, "B": -3})
# if A and B cancel out, we can still determine X
@cache
def resolve(point):
    # if point has no equation, its position is unknown
    # but we can still keep it as a free variable
    if point not in pivots:
        return (Fraction(0), Fraction(0), {point: Fraction(1)})

    other_points, (rx, ry) = pivots[point]

    # start with the fixed coordinates from the equation.
    result_x = rx
    result_y = ry

    # keep track of any unknown points that remain.
    free = {}

    # replace every point with its own equation
    for other_point, coeff in other_points.items():
        other_x, other_y, other_unknown = resolve(other_point)
        result_x -= coeff * other_x
        result_y -= coeff * other_y
        for unknown_point, unknown_coeff in other_unknown.items():
            new_coeff = free.get(unknown_point, 0) - coeff * unknown_coeff

            # if an point cancels out completely, remove it
            if new_coeff == 0:
                free.pop(unknown_point, None)
            else:
                free[unknown_point] = new_coeff

    return (result_x, result_y, free)


x, y, free = resolve("X")
print(f"{x},{y}")
