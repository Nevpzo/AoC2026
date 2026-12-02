p = open("./AoC/2026/D2/input.txt").read().strip()
f = lambda p, e: next(i for i in range(1, 7) if "roygbv"[(p+i)%6] == e)
print(__import__('functools').reduce(lambda a, c: (a[0]+f(a[1],c), (a[1]+f(a[1],c))%6), p, [0, 0])[0])
