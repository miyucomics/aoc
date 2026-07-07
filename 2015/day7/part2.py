from functools import cache

OPERATIONS = {
    "AND": lambda a, b: a & b,
    "OR": lambda a, b: a | b,
    "LSHIFT": lambda a, b: (a << b) & 0xFFFF,
    "RSHIFT": lambda a, b: a >> b,
}

wires = {}
with open("input.txt") as file:
    for line in file.read().splitlines():
        expression, target = line.split(" -> ")
        wires[target] = tuple(expression.split())


@cache
def resolve(wire):
    if wire.isdigit():
        return int(wire)

    match wires[wire]:
        case (value,):
            return resolve(value)
        case ("NOT", operand):
            return ~resolve(operand) & 0xFFFF
        case (left, op, right):
            return OPERATIONS[op](resolve(left), resolve(right))


wires["b"] = (str(resolve("a")),)
resolve.cache_clear()
print(resolve("a"))
