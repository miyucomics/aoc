import json


def total(node):
    if isinstance(node, int):
        return node
    if isinstance(node, list):
        return sum(total(item) for item in node)
    if isinstance(node, dict):
        if "red" in node.values():
            return 0
        return sum(total(value) for value in node.values())
    return 0


with open("input.txt") as file:
    print(total(json.load(file)))
