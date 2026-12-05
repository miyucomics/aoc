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
frontier = [0]
while frontier:
    value = frontier.pop()
    for button in buttons:
        result = button(value)
        if result < 10000 and result not in reachable:
            frontier.append(result)
            reachable.add(result)

print(sum(reachable))
