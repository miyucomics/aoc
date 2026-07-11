# a-z without the unrepresentable characters
alphabet = "abcdefghjkmnpqrstuvwxyz"
base = len(alphabet)

# real letter value of each digit for sequences
real = [ord(char) for char in alphabet]


def encode(password):
    digits = []
    for i, c in enumerate(password):
        if c in "iol":
            digits.append(alphabet.index(chr(ord(c) + 1)))
            digits.extend([0] * (len(password) - i - 1))
            return digits
        digits.append(alphabet.index(c))
    return digits


def increment(digits):
    for i in range(len(digits) - 1, -1, -1):
        digits[i] += 1
        if digits[i] < base:
            return
        digits[i] = 0  # wrap and carry left


def valid(digits):
    return len({a for a, b in zip(digits, digits[1:]) if a == b}) >= 2 and any(
        real[a] + 1 == real[b] and real[b] + 1 == real[c]
        for a, b, c in zip(digits, digits[1:], digits[2:])
    )


with open("input.txt") as file:
    password = file.read().strip()
    digits = encode(password)

    # if the password is dirty, increment has skipped us to something
    # otherwise, increment by one since this might be a good password
    # we want the password *after* a good password
    if not set(password) & set("iol"):
        increment(digits)

    while not valid(digits):
        increment(digits)
    increment(digits)
    while not valid(digits):
        increment(digits)

    print("".join(alphabet[digit] for digit in digits))
