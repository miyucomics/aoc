from hashlib import md5

with open("input.txt") as file:
    base = md5(file.read().strip().encode())

n = 1
while True:
    copy = base.copy()
    copy.update(str(n).encode())
    digest = copy.hexdigest()
    if digest.startswith("000000"):
        print(n)
        exit()
    n += 1
