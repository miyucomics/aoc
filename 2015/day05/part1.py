answer = 0

with open("input.txt") as file:
    for line in file.read().splitlines():
        if any(banned in line for banned in ["ab", "cd", "pq", "xy"]):
            continue

        prev = None
        repeated_char = False
        vowel_count = 0

        for char in line:
            if char == prev:
                repeated_char = True
            if char in "aeiou":
                vowel_count += 1
            prev = char

        if vowel_count >= 3 and repeated_char:
            answer += 1

print(answer)
