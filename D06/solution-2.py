# Doesn't fully solve the problem, we output all rotations of the grid and try them one by one

from collections import deque
from math import isqrt

INPUT = "./AoC/2026/D6/input.txt"

ANCHORS = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}

TARGET = 2026


def parse_input(path):
    graph = {}

    with open(path, "r") as f:
        for line in f:
            if not line.strip():
                continue

            a, neighbors = line.strip().split("-")
            a = int(a)

            graph.setdefault(a, set())

            for b in map(int, neighbors.split(",")):
                graph[a].add(b)
                graph.setdefault(b, set()).add(a)

    return graph


def bfs(graph, start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        node = queue.popleft()

        for neighbor in graph[node]:
            if neighbor not in distances:
                distances[neighbor] = distances[node] + 1
                queue.append(neighbor)

    return distances


def solve():
    graph = parse_input(INPUT)

    # La grille est carrée
    size = isqrt(len(graph))

    print(f"Nombre de lumières : {len(graph)}")
    print(f"Taille de la grille : {size} x {size}")

    corners = [node for node in graph if len(graph[node]) == 2]

    corner_distances = {
        corner: bfs(graph, corner)
        for corner in corners
    }

    center_candidates = [
        node
        for node in graph
        if all(
            corner_distances[corner][node] == size - 1
            for corner in corners
        )
    ]

    center = center_candidates[0]
    print(f"p1: {center}")

    corner_a, corner_b = next(
        (a, b)
        for a in corners
        for b in corners
        if a != b and corner_distances[a][b] == size - 1
    )

    da = corner_distances[corner_a]
    db = corner_distances[corner_b]

    coordinates = {}

    for node in graph:
        x = (da[node] + db[node] - (size - 1)) // 2
        y = (da[node] - db[node] + (size - 1)) // 2

        coordinates[node] = (x, y)

    transforms = [
        lambda x, y: (x, y),
        lambda x, y: (x, -y),
        lambda x, y: (-x, y),
        lambda x, y: (-x, -y),
        lambda x, y: (y, x),
        lambda x, y: (y, -x),
        lambda x, y: (-y, x),
        lambda x, y: (-y, -x),
    ]

    x1, y1 = coordinates[1]
    x2, y2 = coordinates[2]
    x3, y3 = coordinates[3]
    xt, yt = coordinates[TARGET]

    expected_12 = (
        ANCHORS[2][0] - ANCHORS[1][0],
        ANCHORS[2][1] - ANCHORS[1][1],
    )

    expected_13 = (
        ANCHORS[3][0] - ANCHORS[1][0],
        ANCHORS[3][1] - ANCHORS[1][1],
    )

    for i, transform in enumerate(transforms):
        x1, y1 = transform(*coordinates[1])
        x, y = transform(*coordinates[2026])

        x += 47 - x1
        y += 30 - y1

        print(f"Orientation {i}: ({x},{y})")

if __name__ == "__main__":
    solve()
