with open("input.txt") as file:
    parts = [line.split(": ")[1] for line in file.read().splitlines()]
    seed, start, length = parts[0], int(parts[1]), int(parts[2])

required_length = start + length
password = seed
step = 0
while len(password) < required_length:
    password = password + password[step : (step * 2) + 1][::-1]
    step += 1

print(password[start - 1 : start + length - 1])
