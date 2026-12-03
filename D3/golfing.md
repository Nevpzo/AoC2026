# AoC2026 - Day 3 golfing

Day 3's problem is about finding all aligned (part 1) and rotated (part 2) tree squares in a grid. [[More details]](https://adventofcode.com/2026/day/3)

### Part 1

First, to count all aligned squares, once we found a tree, we simply check the squares with all possible sidelength. So with `r` the row of the top left corner, `c` the column of the top left corner and `d` the sidelength, we check:
```py
(r,c) -------- (r,c+d)
  |                |
  |                |
  |                |
(r+d,c) ------ (r+d,c+d)
```

We thus land on this solution:

```py
grid = [[int(char == '#') for char in row] for row in
                    open("./AoC/2026/D3/grid.txt").read().strip().splitlines()]

count = 0

for r in range(len(grid)):
    for c in range(len(grid[0])):
        if grid[r][c] != 1:
            continue

        for length in range(1, min(len(grid) - r, len(grid[0]) - c)):
            if (grid[r][c+length]   == 1 and
                grid[r+length][c]   == 1 and
                grid[r+length][c+length] == 1):
                count +=1

print(count)
```

### Part 2

The elves now need us to count rotated squares too. This time, we will check every tree against every tree to the right and below it. We can then create a square from this edge by rotating it 90°, if trees are on each corner of the square, we add it to the count.

For two trees $A$ and $B$ with coordinates $(x, y)$ $(x+dx, y+dy)$, we can construct $C$ and $D$ the two other cornes as follows:

$$
\begin{aligned}
C & = A + (-dy, dx) = (x-dy, y+dx) \\
D & = B + (-dy, dx) = (x+dx-dy, y+dy+dx)    
\end{aligned}
$$

In Python, we start by build a set containing all tree positions `trees`. Using a set allows us to quickly check wheter a coordinate is a tree or not latter on with `(x, y) in trees`.

We then try every possible pair of trees as a potential edge of a square using `itertools.combinations`. This approach avoids checking duplicates like `(A, B)` and `(B, A)`. Once we have a pair, we compute the coordinates of the two other corners and check whether they contain trees. If they do, we add the square to the `squares` set, storing its four corners in a `frozenset`. This way, the order of the corners doesn't matter, and duplicates are automatically ignored by the `squares` set.

```py
from itertools import combinations
grid = [[int(char == '#') for char in row] for row in
                    open("./AoC/2026/D3/grid.txt").read().strip().splitlines()]

trees = {
    (x, y)
    for y, row in enumerate(grid)
    for x, cell in enumerate(row)
    if cell
}

squares = set()

for (x1, y1), (x2, y2) in combinations(trees, 2):
    dx, dy = x2 - x1, y2 - y1

    # Rotate the edge 90 degrees
    px, py = -dy, dx

    x3, y3 = x1 + px, y1 + py
    x4, y4 = x2 + px, y2 + py

    if (x3, y3) in trees and (x4, y4) in trees:
        squares.add(frozenset(((x1, y1), (x2, y2),
                               (x3, y3), (x4, y4))))

print(len(squares))
```

---

### Going golfing ⛳

Once both solutions are working, we can start compacting them. Let's start with **part 1**.

The first obvious improvement is to use booleans instead of integers in our grid. Since Python treats `True` as `1` and `False` as `0`, we don't need to convert `char == '#'` to an integer. We can also use the boolean values directly in our conditions, removing the `== 1` comparisons. Opening the file and also be done without `.read().strip().splitlines()`

Thus, our grid becomes:

```py
grid = [[chr == '#' for chr in row] for row in open("./AoC/2026/D3/input.txt")]
```

and our condition:
```py
if (grid[r][c+length] and grid[r+length][c] and grid[r+length][c+length]):
    count +=1
```

We can then simplify the counting loop. Instead of incrementing count every time we find a square, we can use Python's `sum()` function with a generator expression.

```py
print(sum(
    grid[r][c] and grid[r][c + l] and
    grid[r + l][c] and grid[r + l][c + l]
    for r in range(len(grid))
    for c in range(len(grid[0]))
    for l in range(1, min(len(grid) - r, len(grid[0]) - c))
))
```

Note that the `grid[r][c]` conditions reappears as we removed the first `if grid[r][c] != 1` condition.

We then remove line breaks and reduce variable names to single letters:

```py
g = [[c == '#' for c in r] for r in open("./AoC/2026/D3/grid.txt")]
print("p1:", sum(g[r][c] and g[r][c+l] and g[r+l][c] and g[r+l][c+l] for r in range(len(g)) for c in range(len(g[0])) for l in range(1, min(len(g)-r, len(g[0])-c))))
```

For **part 2**, we can apply similar ideas. We keep the same file loading as before. The `trees` set can also stay the same as in the normal solution.

Thus, we only have the main block to tacke.
```py

for (x1, y1), (x2, y2) in combinations(trees, 2):
    dx, dy = x2 - x1, y2 - y1

    # Rotate the edge 90 degrees
    px, py = -dy, dx

    x3, y3 = x1 + px, y1 + py
    x4, y4 = x2 + px, y2 + py

    if (x3, y3) in trees and (x4, y4) in trees:
        squares.add(frozenset(((x1, y1), (x2, y2),
                               (x3, y3), (x4, y4))))
```

First, we replace tuples `(x1, y1)`, `(x2, y2)` with $a = (x_1, y_1)$ and $b = (x_2, y_2)$. We also put `dx` and `dy` in a single tuple `d`. This way `px` and `py` are replace with `-d[1]` and `d[0]`.  Similarly `x3`, `y3` `x4` and `y4` and replaced with tuples `p` and `q`.

```py

for a, b in combinations(trees, 2):
    d = (b[0] - a[0], b[1] - a[1])

    p = (a[0] - d[1], a[1] + d[0])
    q = (b[0] - d[1], b[1] + d[0])

    if p in trees and q in trees:
        squares.add(frozenset((a, b, p, q)))
```

The next step is to spam our good friend the walrus operator `:=` and turn this loop into a set comprehension. The `if` condition let's us compute and define `d`, `p` and `p`. `a` and `b` are set by `itertools.combinations`.

```py
squares = {frozenset((a, b, p, q))
    for a, b in  combinations(t, 2)
    if (d := (b[0] - a[0], b[1] - a[1]))
    and (p := (a[0] - d[1], a[1] + d[0])) in trees
    and (q := (b[0] - d[1], b[1] + d[0])) in trees}
```

Finally, we can gain a line by importing `itertools.combinations` using `__import__('itertools).combinations` directly in our loop. The whole structure is then put directly in the `len()` operator and printed.

```py
print("p2:", len({
    frozenset((a, b, p, q))
    for a, b in  __import__('itertools').combinations(t, 2)
    if (d := (b[0] - a[0], b[1] - a[1]))
    and (p := (a[0] - d[1], a[1] + d[0])) in trees
    and (q := (b[0] - d[1], b[1] + d[0])) in trees
}))
```

As usual, we remove linebreaks and shorten variable names:
```py
g = [[c == '#' for c in r] for r in open("./AoC/2026/D3/input.txt")]
t = {(x, y) for y, row in enumerate(g) for x, cell in enumerate(row) if cell}
print("p2:", len({frozenset((a, b, p, q)) for a, b in  __import__('itertools').combinations(t, 2) if (d := (b[0] - a[0], b[1] - a[1])) and (p := (a[0] - d[1], a[1] + d[0])) in t and (q := (b[0] - d[1], b[1] + d[0])) in t }))
```

We’re down to 4 lines for a solution of **part 1** and **part 2**. Not quite a hole in one, but a respectable round of golf 🏌️
