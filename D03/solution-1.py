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
