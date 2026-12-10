import re
import sympy as sp

INPUT_FILE = "./AoC/2026/D7/input.txt"
TARGET = "X"

equations = []
names = set()

with open(INPUT_FILE) as f:
    lines = [line.strip() for line in f if line.strip()]

for line in lines:
    # A is at x,y
    match = re.fullmatch(r"([A-Z]+) is at (-?\d+),(-?\d+)", line)

    if match:
        name, x, y = match.groups()
        names.add(name)

        equations.append(({name: 1}, int(x), int(y)))
        continue

    # B is +dx,-dy from A
    match = re.fullmatch(r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)", line)

    if match:
        name, dx, dy, reference = match.groups()
        names.update([name, reference])

        equations.append(({name: 1, reference: -1}, int(dx), int(dy)))
        continue

    # C is between A and B
    match = re.fullmatch(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line)

    if match:
        name, a, b = match.groups()
        names.update([name, a, b])

        equations.append(({name: 2, a: -1, b: -1}, 0, 0))
        continue

names = sorted(names)
indices = {name: i for i, name in enumerate(names)}

def solve_coordinate(axis):
    matrix = sp.zeros(len(equations), len(names))
    r = sp.zeros(len(equations), 1)

    for row, (coefficients, x, y) in enumerate(equations):
        for name, coefficient in coefficients.items():
            matrix[row, indices[name]] += coefficient

        r[row] = (x, y)[axis]

    # Solve all
    solution, parameters = matrix.gauss_jordan_solve(r)

    target_value = solution[indices[TARGET]]

    return sp.simplify(target_value)


x = solve_coordinate(0)
y = solve_coordinate(1)

print(f"{TARGET} coordinates: {x},{y}")
