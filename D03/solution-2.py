from itertools import combinations
grid = [[int(char == '#') for char in row] for row in
                    open("./AoC/2026/D3/input.txt").read().strip().splitlines()]

trees = {
    (x, y)
    for y, row in enumerate(grid)
    for x, cell in enumerate(row)
    if cell
}

squares = set()

for (x1, y1), (x2, y2) in combinations(trees, 2):
    dx, dy = x2 - x1, y2 - y1

    # Rotate the edge 90 degrees
    px, py = -dy, dx

    x3, y3 = x1 + px, y1 + py
    x4, y4 = x2 + px, y2 + py

    if (x3, y3) in trees and (x4, y4) in trees:
        squares.add(frozenset(((x1, y1), (x2, y2),
                               (x3, y3), (x4, y4))))

print(len(squares))
