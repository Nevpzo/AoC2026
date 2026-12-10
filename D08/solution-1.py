SEED   = "gncqthjs"
START  = 1391
LENGTH = 16

i = 0
while len(SEED) < START+LENGTH:
    SEED += SEED[i:2*i+1][::-1]
    i += 1

print(SEED[START-1:START+LENGTH-1])

# Golf
print(__import__('functools').reduce(lambda s,i:s+s[i:2*i+1][::-1],range(60),"gncqthjs")[1390:1406])
