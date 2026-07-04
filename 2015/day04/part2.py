import hashlib

with open("input.txt") as file:
    key = file.read().strip()

n = 1
while True:
    digest = hashlib.md5(f"{key}{n}".encode()).hexdigest()
    if digest.startswith("000000"):
        print(n)
        exit()
    n += 1
