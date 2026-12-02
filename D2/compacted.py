# part 1
p = open("./AoC/2026/D2/input.txt").read().strip()
f = lambda p, e: next(i for i in range(1, 7) if "roygbv"[(p+i)%6] == e)
print(__import__('functools').reduce(lambda a, c: (a[0]+f(a[1],c), (a[1]+f(a[1],c))%6), p, [0, 0])[0])

# part 2
n = open("./AoC/2026/D2/input.txt").read().strip()
f = lambda p, e: next(i for i in range(1, 7) if "roygbv"[(p+i)%6] == e)
print(__import__('functools').reduce(lambda state, p: (((state[0] + (dist := f(state[0], p))) % 6, state[1] + dist + (o - 1) * 6) if (o := n.count(p)) else state), "rvbgyo", [0, 0])[1])
