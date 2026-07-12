def of_note(x):
    return x in "0123456789-"


answer = 0

with open("input.txt") as file:
    buffer = ""
    for char in file.read().strip():
        if of_note(char):
            buffer += char
        else:
            if len(buffer) > 0 and buffer != "-":
                answer += int(buffer)
                buffer = ""
    if len(buffer) > 0 and buffer != "-":
        answer += int(buffer)

print(answer)
