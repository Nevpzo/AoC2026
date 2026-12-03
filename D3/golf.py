g = [[c == '#' for c in r] for r in open("./AoC/2026/D3/input.txt")]
print("p1:", sum(g[r][c] and g[r][c + l] and g[r + l][c] and g[r + l][c + l] for r in range(len(g)) for c in range(len(g[0])) for l in range(1, min(len(g) - r, len(g[0]) - c))))

# print("p1:", 
#       sum(g[r][c] and g[r][c + l] and g[r + l][c] and g[r + l][c + l]
#           for r in range(len(g))
#           for c in range(len(g[0]))
#           for l in range(1, min(len(g) - r, len(g[0]) - c))
#           )
#     )
