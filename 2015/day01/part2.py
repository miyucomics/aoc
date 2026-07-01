answer = 0

with open("input.txt") as file:
    for i, char in enumerate(file.read().strip()):
        if char == "(":
            answer += 1
        else:
            answer -= 1
        if answer == -1:
            print(i + 1)
            exit()
