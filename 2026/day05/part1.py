def make_button(token):
    content = token[1:-1]
    if "->" in content:
        old, new = content.split("->")
        return lambda x: int(str(x).replace(old, new))

    if content == "bksp":
        return lambda x: x // 10
    if content == "oct":
        return lambda x: int(oct(x)[2:])
    if content[0] == "*":
        factor = int(content[1:])
        return lambda x: x * factor
    if content[0] == "/":
        divisor = int(content[1:])
        return lambda x: x // divisor

    return lambda x: int(str(x) + content)


with open("input.txt") as file:
    buttons = [make_button(token) for token in file.read().strip().split()]

possible = {0}
for i in range(3):
    for value in list(possible):
        for button in buttons:
            possible.add(int(button(value)))

print(sum(possible))
