import numpy as np
from queue import Queue

file = open("./AoC/2026/D10/short-input.txt").read()

mazes = [maze.split('\n') for maze in file.split('\n\n')]

# Fit to problem from Michael Gold at https://medium.com/@msgold/using-python-to-create-and-solve-mazes-672285723c96
def path_find(maze, source, target):
    maze = np.array([list(row) for row in maze])
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    visited = np.zeros_like(maze, dtype=bool)
    visited[source] = True

    queue = Queue()
    queue.put((source, []))

    while not queue.empty():
        (node, path) = queue.get()
        for dx, dy in directions:
            next = (node[0]+dx, node[1]+dy)
            if next == target:
                return path + [next]
            
            if (next[0] >= 0 and next[1] >= 0 and
                next[0] < maze.shape[0] and next[1] < maze.shape[1] and
                maze[next] != '#' and not visited[next]):
                
                visited[next] = True
                queue.put((next, path+[next]))

def solve_maze(maze):
    h, w = len(maze), len(maze[0])
    start = []
    end   = []
    for row in range(h):
        for col in range(w):
            if maze[row][col] == "@":
                start.append((row, col))
            if maze[row][col] == "S":
                end.append((row, col))

    paths = []
    for robot in range(len(start)):
        paths.append(len(path_find(maze, start[robot], end[robot])))
        
    return sum(paths)

mult = 1
for maze in mazes:
    mult *= solve_maze(maze)
print(mult)
