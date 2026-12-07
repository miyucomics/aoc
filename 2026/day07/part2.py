statements = []

with open("input.txt") as file:
    for line in file.read().splitlines():
        parts = line.split(" ")
        if parts[2] == "at":
            x, y = map(int, parts[3].split(","))
            statements.append(("at", parts[0], x, y))
        elif parts[2] == "between":
            statements.append(("between", parts[0], parts[3], parts[5]))
        else:
            x, y = map(int, parts[2].split(","))
            statements.append(("offset", parts[0], x, y, parts[4]))


known = {}


def learn(name, pos):
    if name in known:
        return False
    known[name] = pos
    return True


changed = True
while changed and "X" not in known:
    changed = False

    for statement in statements:
        kind = statement[0]
        if kind == "at":
            _, this, x, y = statement
            changed |= learn(this, (x, y))
        elif kind == "offset":
            _, this, dx, dy, ref = statement
            if ref in known:
                rx, ry = known[ref]
                changed |= learn(this, (rx + dx, ry + dy))
            elif this in known:
                px, py = known[this]
                changed |= learn(ref, (px - dx, py - dy))
        elif kind == "between":
            _, this, a, b = statement
            if a in known and b in known:
                ax, ay = known[a]
                bx, by = known[b]
                changed |= learn(this, ((ax + bx) // 2, (ay + by) // 2))
            elif this in known and a in known:
                px, py = known[this]
                ax, ay = known[a]
                changed |= learn(b, (2 * px - ax, 2 * py - ay))
            elif this in known and b in known:
                px, py = known[this]
                bx, by = known[b]
                changed |= learn(a, (2 * px - bx, 2 * py - by))

print(f"{known["X"][0]},{known["X"][1]}")
