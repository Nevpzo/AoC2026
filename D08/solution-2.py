from math import isqrt

SEED = "gncqthjs"
START = 1391 + 10**14
LENGTH = 16

def char_at(p):
    while p >= len(SEED):
        i = (isqrt(8*(p-8)+1)-1)//2
        t = 8 + i*(i+1)//2
        p = 2*i - (p-t)
    return SEED[p]

print(''.join(char_at(p) for p in range(START-1, START+LENGTH-1)))
