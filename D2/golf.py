n = open("./AoC/2026/D2/input.txt").read().strip()
f = lambda n, e: next(i for i in range(1, 7) if "roygbv"[(n+i)%6] == e)
print("p1:", __import__('functools').reduce(lambda a, c: (a[0]+f(a[1],c), (a[1]+f(a[1],c))%6), n, [0, 0])[0])
print("p2:", __import__('functools').reduce(lambda a, p: (((a[0] + (d := f(a[0], p))) % 6, a[1] + d + (o - 1) * 6) if (o := n.count(p)) else a), "rvbgyo", [0, 0])[1])
