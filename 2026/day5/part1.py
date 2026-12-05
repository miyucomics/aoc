def make_button(token):
    match token[1:-1]:
        case "bksp":
            return lambda x: x // 10
        case "oct":
            return lambda x: int(f"{x:o}")
        case token if "->" in token:
            old, new = token.split("->")
            return lambda x: int(str(x).replace(old, new) or "0")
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

possible = {0}
for _ in range(3):
    possible |= {button(value) for value in possible for button in buttons}

print(sum(possible))
