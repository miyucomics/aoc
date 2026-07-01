answer = 0

with open("input.txt") as file:
    for char in file.read().strip():
        if char == "(":
            answer += 1
        else:
            answer -= 1

print(answer)
