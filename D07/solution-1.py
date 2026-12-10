input = open("./AoC/2026/D7/input.txt").read().splitlines()

definitions = {}

for elem in input:
    if "is at" in elem:
        name, coords = elem.split(" is at ")
        definitions[name] = ("at", tuple(map(int, coords.split(","))))

    elif "from" in elem:
        left, reference = elem.split(" from ")
        name, offset = left.split(" is ")
        dx, dy = map(int, offset.replace("+", "").split(","))
        definitions[name] = ("from", reference, dx, dy)

    elif "between" in elem:
        name, points = elem.split(" is between ")
        a, b = points.split(" and ")
        definitions[name] = ("between", a, b)


def get_coords(name):
    definition = definitions[name]
    operation = definition[0]

    if operation == "at":
        return definition[1]

    elif operation == "from":
        _, reference, dx, dy = definition
        x, y = get_coords(reference)
        return (x + dx, y + dy)

    elif operation == "between":
        _, a, b = definition
        x1, y1 = get_coords(a)
        x2, y2 = get_coords(b)
        return ((x1 + x2) // 2, (y1 + y2) // 2)


print("SHOVEL:", get_coords("SHOVEL"))
