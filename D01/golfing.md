# AoC2026 - Day 1 golfing

Day 1 asks us to find the three most (part 1) and least (part 2) common numbers in our input, then multiply each group together. Both parts are solved together.

We start by reading the input into a list of integers. Then, we remove duplicates, count how often each number appears, and sort the numbers by their frequency.

```py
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
```

### Going golfing ⛳

Let's start with the input loading. Instead of storing the file path in a separate variable and converting each line manually, we can use `map()` to convert the lines to integers. The starred expression unpacks the iterator into a list. We can also remove the descriptive prints.

Thus, we get:
```py
with open("./AoC/2026/D1/input.txt") as f: original = [*map(int, f)]
noDup = list(set(original))
common = []

for n in noDup:
    common.append(original.count(n))

common, noDup = zip(*sorted(zip(common, noDup)))
print([noDup[-1], noDup[-2], noDup[-3]], noDup[-1] * noDup[-2] * noDup[-3])
print([noDup[0], noDup[1], noDup[2]], noDup[0] * noDup[1] * noDup[2])
```

Next, we can replace the loop that fills `common` with a list comprehension. This gives us the same list of frequencies in a single line:

```py
with open("./AoC/2026/D1/input.txt") as f: original = [*map(int, f)]
noDup = list(set(original))
common = [original.count(n) for n in noDup]

common, noDup = zip(*sorted(zip(common, noDup)))
print([noDup[-1], noDup[-2], noDup[-3]], noDup[-1] * noDup[-2] * noDup[-3])
print([noDup[0], noDup[1], noDup[2]], noDup[0] * noDup[1] * noDup[2])
```

Instead of first creating `common` and `noDup` then counting them, we can directly generate (frequency, number) pairs for every unique number and sort them. The `sorted()` call orders the pairs by frequency, with the number itself breaking ties. We then use `zip(*...)` to split the sorted pairs back into the frequency and number sequences.

```py
with open("./AoC/2026/D1/input.txt") as f: original = [*map(int, f)]
common, noDup = zip(*sorted((original.count(n), n) for n in set(original)))
print([noDup[-1], noDup[-2], noDup[-3]], noDup[-1] * noDup[-2] * noDup[-3])
print([noDup[0], noDup[1], noDup[2]], noDup[0] * noDup[1] * noDup[2])
```

At this point, `noDup` is already sorted from least to most common. The last three entries are the most common numbers, and the first three are the least common.

We can shorten the final multiplication by using slices to select the two groups and a loop to print both results. Reversing the last three entries gives us the most common numbers in descending order, matching the output of our original solution.

```py
with open("./AoC/2026/D1/input.txt") as f: original = [*map(int, f)]
common, noDup = zip(*sorted((original.count(n), n) for n in set(original)))
for z in (noDup[-3:][::-1], noDup[:3]): print(list(z), z[0] * z[1] * z[2])
```

Lastly, we shorten variable names:
```py
with open("./AoC/2026/D1/input.txt") as f: o = [*map(int, f)]
c, d = zip(*sorted((o.count(n), n) for n in set(o)))
for z in (d[-3:][::-1], d[:3]): print(list(z), z[0] * z[1] * z[2])
```

Since the rules don't list a par, I'm calling 3 lines a birdie 🐦
