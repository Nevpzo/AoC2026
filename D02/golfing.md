# AoC2026 - Day 2 golfing

This markdown is here to explain how I went from `solution-1.py` and `solution-2.py` to their compacted version in `compacted.py`.

 My solution to D2's problem was in two very similar parts:

### Part 1
```py

waypoints = "roygbv"
program = open("./AoC/2026/D2/input.txt").read().strip()

def find_next(arr, pos, e):
    for i in range(1, len(arr) + 1):
        if arr[(pos + i) % len(arr)] == e:
            return i

pos = 0
total_dist = 0

for p in program:
    dist = find_next(waypoints, pos, p)

    total_dist += dist
    pos = (pos + dist) % len(waypoints)
print("Total distance:", total_dist)
```

### Part 2:
```py
waypoints = "roygbv"
program = open("./AoC/2026/D2/input.txt").read().strip()

def find_next(arr, pos, e):
    for i in range(1, len(arr) + 1):
        if arr[(pos + i) % len(arr)] == e:
            return i

counts = {p: program.count(p) for p in waypoints}
order = "rvbgyo"

pos = 0
total_dist = 0
optimised = ""

for p in order:
    if counts[p] == 0:
        continue

    dist = find_next(waypoints, pos, p)

    total_dist += dist + (counts[p] - 1) * len(waypoints)
    pos = (pos + dist) % len(waypoints)
    optimised += p * counts[p]

# print("Optimised program:", optimised)
print("Total distance:", total_dist)
```

## Compacting

Once a solution was found, compaction could start from **part 1**.

The first obvious improvements were to remove `waypoints` (it never changing through the program), and combine `pos` and `total_dist` into a single `state` variable. Operations such as `len(waypoints)` can also be changed to their value. Updating state can also be made into a single line. Thus:

```py
program = open("./AoC/2026/D2/input.txt").read().strip()

def find_next(pos, e):
    for i in range(1, 7):
        if "roygbv"[(pos + i) % 6] == e:
            return i

state = [0, 0]

for p in program:
    dist = find_next(state[0], p)
    state[0], state[1] = (state[0] + dist) % 6, state[1] + dist
print("Total distance:", state[1])
```

From there, the `find_next()` function can be turned into an anonymous `lambda` function and the `for` loop can be reduced using python's `next()` method. `next()` returns the first item from an iterator. Here, it is used with a generator expression to find the first distance that reaches the requested colour.

The expression `i for i in range(1, 7) if ...` goes through distances from 1 to 6, but only yields those for which the condition is true. `next()` then returns the first matching distance.

This is equivalent to our original `for` loop and `if` statement, but written in one line.

```py
find_next = lambda pos, e: next(i for i in range(1, 7) if "roygbv"[(pos+i)%6] == e)
```

The next step is to replace the second `for` loop using `functools.reduce()`. To do so, we define a function `step()` doing a single step of the loop when called.

The function takes the current state and the next program character as arguments. It then calculates and returns the updated state:

```py
def step(state, color):
    position, total_distance = state
    return (position + find_next(position, color)) % 6, total_distance + find_next(position, color)
```

We can then replace the loop with `functools.reduce()`, which repeatedly applies our function to an accumulated value and each item in an iterable.

```py
from functools import reduce
program = open("./AoC/2026/D2/input.txt").read().strip()

find_next = lambda position, color: next(i for i in range(1, 7) if "roygbv"[(position+i)%6] == color)

def step(state, color):
    position, total_distance = state
    return (position + find_next(position, color)) % 6, total_distance + find_next(position, color)

state = reduce(step, program, [0, 0])
print("Total distance:", state[1])
```

We can then inline `step()` as a lambda, removing the need for a separate function. This function is then put directly in the `reduce()` expression, itself embeded in the `print()` call.

```
step = lambda state, color: ((state[0] + find_next(state[0], color)) % 6, state[1] + find_next(state[0], color))
```

Full code:
```py
from functools import reduce
program = open("./AoC/2026/D2/input.txt").read().strip()
find_next = lambda position, color: next(i for i in range(1, 7) if "roygbv"[(position+i)%6] == color)
print("p1:", reduce(lambda state, color: ((state[0] + find_next(state[0], color)) % 6, state[1] + find_next(state[0], color)), program, [0, 0])[1])
```

Finally, `functools` is imported using `__import__('functools')` and variable names a reduced to single letters.

```py
n = open("./AoC/2026/D2/input.txt").read().strip()
f = lambda n, e: next(i for i in range(1, 7) if "roygbv"[(n+i)%6] == e)
print("p1:", __import__('functools').reduce(lambda a, c: (a[0]+f(a[1],c), (a[1]+f(a[1],c))%6), n, [0, 0])[0])
```

For **part 2**, we need to rearrange the original program to make the robot travel as far as possible.

Since each colour appears exactly once in the waypoint sequence, the optimal order is to process the colours in the order `'rvbgyo'`. This means starting at red, then visiting the remaining colours in reverse waypoint order. Since the waypoint sequence is circular, the maximum possible distance between two different colours is 5 spaces. By processing the colours in reverse waypoint order, every colour change requires exactly 5 spaces, making this the optimal order.

We first count how many times each colour appears in the original program:

```py
counts = {p: program.count(p) for p in waypoints}
order = "rvbgyo"
```

We can then process each colour in that order. If a colour does not appear in the program, we simply skip it.

The difference compared to **part 1** is that we no longer need to calculate the distance for every instruction individually. Once the robot reaches a colour, every additional occurrence of that colour requires exactly one full revolution of the waypoint sequence, which is 6 spaces.

We can therefore calculate the distance for each colour by adding the distance to reach it for the first time, plus 6 for every remaining occurrence. The robot's position only needs to be updated using the first distance, since travelling a full revolution does not change its position.

```py
waypoints = "roygbv"
program = open("./AoC/2026/D2/input.txt").read().strip()

def find_next(arr, pos, e):
    for i in range(1, len(arr) + 1):
        if arr[(pos + i) % len(arr)] == e:
            return i

counts = {p: program.count(p) for p in waypoints}
order = "rvbgyo"

pos = 0
total_dist = 0
optimised = ""

for p in order:
    if counts[p] == 0:
        continue

    dist = find_next(waypoints, pos, p)

    total_dist += dist + (counts[p] - 1) * 6
    pos = (pos + dist) % 6
    optimised += p * counts[p]

print("Total distance:", total_dist)
```

As in **part 1**, we can combine `pos` and `total_dist` into a single `state` variable. We can also remove the counts dictionary and use `program.count(p)` directly instead.

The condition checking whether the colour appears in the program can be combined with the assignment using the walrus operator `:=`. This allows us to store the count and check whether it is zero in the same expression.


```py
waypoints = "roygbv"
program = open("./AoC/2026/D2/input.txt").read().strip()

def find_next(arr, pos, e):
    for i in range(1, len(arr) + 1):
        if arr[(pos + i) % len(arr)] == e:
            return i

order = "rvbgyo"
state = [0, 0]

for p in order:
    if (count := program.count(p)):
        dist = find_next(waypoints, state[0], p)
        state[0] = (state[0] + dist) % 6
        state[1] += dist + (count - 1) * 6

print("Total distance:", state[1])
```

Again using the same logic as **part 1**, we can use `step()` and `reduce()`. Instead of iterating over the original program, we iterate over the optimised colours computed in the dictionnary specified by the `order` string. 

```py
from functools import reduce

waypoints = "roygbv"
program = open("./AoC/2026/D2/input.txt").read().strip()

def find_next(arr, pos, e):
    for i in range(1, len(arr) + 1):
        if arr[(pos + i) % len(arr)] == e:
            return i

order = "rvbgyo"

def step(state, color):
    count = program.count(color)
    if count == 0:
        return state

    distance = find_next(waypoints, state[0], color)
    return (state[0] + distance) % 6, state[1] + distance + (count - 1) * 6

state = reduce(step, order, [0, 0])
print("Total distance:", state[1])
```

From there, we inline the `step()` function as a lambda. The walrus operator can also be used to assign count inside the condition and avoid the need for an explicit assignment. Another walrus is used to compute distance only once.

```py
state = lambda state, color: ((state[0] + (distance := find_next(waypoints, state[0], color))) % 6, state[1] + distance + (count - 1) * 6) if (count := program.count(color)) else state
```

Finally, we replace `waypoints` by its definition, import `functools` with `__import__('functools')`, reuse the compacted `find_next()` method from **part 1**, rename all variables are reduced to single letters and embed everything that can be embeded.


Hence we land on:
```py
n = open("./AoC/2026/D2/input.txt").read().strip()
f = lambda n, e: next(i for i in range(1, 7) if "roygbv"[(n+i)%6] == e)
print("p2:", __import__('functools').reduce(lambda a, p: (((a[0] + (d := f(a[0], p))) % 6, a[1] + d + (o - 1) * 6) if (o := n.count(p)) else a), "rvbgyo", [0, 0])[1])
```

Combining **part 1** and **part 2**:
```py
n = open("./AoC/2026/D2/input.txt").read().strip()
f = lambda n, e: next(i for i in range(1, 7) if "roygbv"[(n+i)%6] == e)
print("p1:", __import__('functools').reduce(lambda a, c: (a[0]+f(a[1],c), (a[1]+f(a[1],c))%6), n, [0, 0])[0])
print("p2:", __import__('functools').reduce(lambda a, p: (((a[0] + (d := f(a[0], p))) % 6, a[1] + d + (o - 1) * 6) if (o := n.count(p)) else a), "rvbgyo", [0, 0])[1])
```

Down to 4 lines, shaved a few strokes off the scorecard. ⛳
