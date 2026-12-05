def make_button(token):
    content = token[1:-1]
    if "->" in content:
        old, new = content.split("->")
        return lambda x: (
            int(str(x).replace(old, new))
            if int(str(x).replace(old, new)) < 10000
            else x
        )

    if content == "bksp":
        return lambda x: x // 10
    if content == "oct":
        return lambda x: int(oct(x)[2:]) if int(oct(x)[2:]) < 10000 else x
    if content[0] == "*":
        factor = int(content[1:])
        return lambda x: x * factor if x * factor < 10000 else x
    if content[0] == "/":
        divisor = int(content[1:])
        return lambda x: x // divisor

    return lambda x: int(str(x) + content) if int(str(x) + content) < 10000 else x


with open("input.txt") as file:
    buttons = [make_button(token) for token in file.read().strip().split()]

possible = {0}
keep_going = True
while keep_going:
    keep_going = False
    for value in list(possible):
        for button in buttons:
            new_value = button(value)
            if new_value not in possible:
                possible.add(button(value))
                keep_going = True

print(sum(possible))
