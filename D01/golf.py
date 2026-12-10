with open("./AoC/2026/D1/input.txt") as f: o = [*map(int, f)]
c, d = zip(*sorted((o.count(n), n) for n in set(o)))
for z in (d[-3:][::-1], d[:3]): print(list(z), z[0] * z[1] * z[2])
