with open("./AoC/2026/D1/short-input.txt") as f: a = [*map(int, f)]
c = {x: a.count(x) for x in set(a)}
s = sorted(c, key=lambda x: (c[x], x))
print(*[(z := s[::-1] if i else s)[:3] for i in (0, 1)], sep="\n")
print(*[__import__('functools').reduce(int.__mul__, z[:3]) for z in (s[::-1], s)], sep="\n")
