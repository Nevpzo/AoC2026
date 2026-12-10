# Golfed but unoptimized
f=lambda b:next(k for k in range(1,len(b)+1) if all(x=='?' or y=='?' or x==y for i,x in enumerate(b) for j,y in enumerate(b) if i%k==j%k))
print((b:=open("./AoC/2026/D4/input.txt").read().splitlines()) and (f(''.join(b)),sum(map(f,b))))

# f = lambda b: next(
#     k for k in range(1, len(b) + 1)
#     if all(
#         x == '?' or y == '?' or x == y
#         for i, x in enumerate(b)
#         for j, y in enumerate(b)
#         if i % k == j % k
#     )
# )
#
# print((b := open("./AoC/2026/D4/input.txt").read().splitlines())
#             and (f(''.join(b)), sum(map(f, b))))


# Optimized but less golfed
def f(b):
    for k in range(1,len(b)+1):
        a=['?']*k
        for i,c in enumerate(b):
            if c!='?':
                if a[i%k] not in ('?',c):break
                a[i%k]=c
        else:return k
print(f(''.join(b := open("./AoC/2026/D4/input.txt").read().splitlines())),sum(map(f,b)))
