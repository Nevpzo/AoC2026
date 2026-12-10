i = ["*7", "*9", "bksp", "0->9", "/3", "1->9", "oct", "3", "5"]
p = lambda d, b: d+b if b.isdigit() and d != '0' else b if b.isdigit() else d.replace(b[0], b[-1]) if '->' in b else str(int(d) * int(b[1:])) if b[0] == "*" else str(int(d) // int(b[1:])) if b[0] == "/" else format(int(d), "o") if b == "oct" else d[:-1] or "0"
print("p1:", sum({int(__import__('functools').reduce(p, s, "0")) for n in range(1, 4) for s in __import__('itertools').product(i, repeat=n)} | {0}))
r = {"0"}
while (new := {p(d, b) for d in r for b in i if len(p(d, b)) < 5} - r) : r |= new
print("p2:", sum(map(int, r)))
