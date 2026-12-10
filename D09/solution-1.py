def grid_print(grid):
    for line in grid:
        s = ""
        for e in line:
            if e == "F":
                s += "╭"
            if e == "7":
                s += "╮"
            if e == "L":
                s += "╰"
            if e == "J":
                s += "╯"
            if e == "-":
                s += "─"
            if e == "|":
                s += "|"
            if e == "#":
                s += "▓"
            if e == ".":
                s += "╴"
        print(s)

def print_time(grid):
    total = 0
    base = {'|':2, '-':3, 'F':5, '7':7, 'L':11, 'J':13, '.':0, '#':0}

    for row in range(h):
        for col in range(w):
            total += base[grid[row][col]] * (1 + row + 1000 * col)
    return total

def lookup(grid, row, col):
    return grid[row][col] if 0 <= row < h and 0 <= col < w else "#"

def forced(grid):
    while True:
        changed = False
        for row in range(h):
            for col in range(w):
                if grid[row][col] == '.':
                    A, B = lookup(grid, row-1, col), lookup(grid, row+1, col)
                    L, R = lookup(grid, row, col-1), lookup(grid, row, col+1)

                    a = A == '.' or A in DOWN
                    b = B == '.' or B in UP
                    l = L == '.' or L in RIGHT
                    r = R == '.' or R in LEFT

                    if sum([a, b, l, r]) == 2:
                        changed = True
                        # Fill with open sides
                        if a and b:
                            grid[row][col] = '|'
                        if a and l:
                            grid[row][col] = 'J'
                        if a and r:
                            grid[row][col] = 'L'
                        if b and l:
                            grid[row][col] = '7'
                        if b and r:
                            grid[row][col] = 'F'
                        if l and r:
                            grid[row][col] = '-'

                    # Complete with filled sides
                    if A in DOWN and L in RIGHT:
                        changed = True
                        grid[row][col] = 'J'
                    if A in DOWN and R in LEFT:
                        changed = True
                        grid[row][col] = 'L'
                    if A in DOWN and B in UP:
                        changed = True
                        grid[row][col] = '|'
                    if L in RIGHT and R in LEFT:
                        changed = True
                        grid[row][col] = '-'
                    if B in UP and R in LEFT:
                        changed = True
                        grid[row][col] = 'F'
                    if B in UP and L in RIGHT:
                        changed = True
                        grid[row][col] = '7'
        if not changed:
            break

grid = []
for line in open("./AoC/2026/D9/input.txt").read().splitlines():
    l = []
    for c in line:
        l.append(c)
    grid.append(l)

h, w = len(grid), len(grid[0])
grid[0][0] = 'F'
UP, DOWN, LEFT, RIGHT = '|LJ', '|7F', '-7J', '-LF'

forced(grid)
print(f'grid size: {h}x{w}')
print(f'print time: {print_time(grid)}')
# grid_print(grid)
