import time
start_time = time.time()

file = "./AoC/2026/D1/input.txt"

with open(file) as file:
    original = [int(line) for line in file]

noDuplicates = list(set(original))
common = []

for n in noDuplicates:
    common.append(original.count(n))

common, noDuplicates = zip(*sorted(zip(common, noDuplicates)))

print("Three most common:")
print(noDuplicates[-3:])
print(noDuplicates[-1] * noDuplicates[-2] * noDuplicates[-3])

print("\nThree least common:")
print(noDuplicates[:3])
print(noDuplicates[0] * noDuplicates[1] * noDuplicates[2])

print("--- %s seconds ---" % (time.time() - start_time))
