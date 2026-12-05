def make_button(token):
    match token[1:-1]:
        case "bksp":
            return lambda x: x // 10
        case "oct":
            return lambda x: int(f"{x:o}")
        case token if "->" in token:
            old, new = token.split("->")
            return lambda x: int(str(x).replace(old, new))
        case token if token.startswith("*"):
            factor = int(token[1:])
            return lambda x: x * factor
        case token if token.startswith("/"):
            divisor = int(token[1:])
            return lambda x: x // divisor
        case token:
            return lambda x: int(f"{x}{token}")


with open("input.txt") as file:
    buttons = [make_button(token) for token in file.read().strip().split()]

reachable = {0}
frontier = {0}
for _ in range(3):
    frontier = {b(v) for v in reachable for b in buttons} - reachable
    reachable |= frontier

print(sum(reachable))
