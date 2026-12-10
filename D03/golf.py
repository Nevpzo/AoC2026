g = [[c == '#' for c in r] for r in open("./AoC/2026/D3/input.txt")]

print("p1:", sum(g[r][c] and g[r][c + l] and g[r + l][c] and g[r + l][c + l] for r in range(len(g)) for c in range(len(g[0])) for l in range(1, min(len(g) - r, len(g[0]) - c))))

# print("p1:", 
#       sum(g[r][c] and g[r][c + l] and g[r + l][c] and g[r + l][c + l]
#           for r in range(len(g))
#           for c in range(len(g[0]))
#           for l in range(1, min(len(g) - r, len(g[0]) - c))
#           )
#     )

t = {(x, y) for y, row in enumerate(g) for x, cell in enumerate(row) if cell}
print("p2:", len({frozenset((a, b, p, q)) for a, b in  __import__('itertools').combinations(t, 2) if (d := (b[0] - a[0], b[1] - a[1])) and (p := (a[0] - d[1], a[1] + d[0])) in t and (q := (b[0] - d[1], b[1] + d[0])) in t }))

# print("p2:", len({
#     frozenset((a, b, p, q))
#     for a, b in  __import__('itertools').combinations(t, 2)
#     if (d := (b[0] - a[0], b[1] - a[1]))
#     and (p := (a[0] - d[1], a[1] + d[0])) in t
#     and (q := (b[0] - d[1], b[1] + d[0])) in t
# }))

