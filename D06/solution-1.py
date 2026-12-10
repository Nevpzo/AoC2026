from collections import deque

connections = open("./AoC/2026/D6/input.txt").read().splitlines()

graph = {}

for con in connections:
    a, b = con.split('-')
    graph.setdefault(a, [])
    for x in b.split(','):
        graph[a].append(x)
        graph.setdefault(x, []).append(a)

corners = [v for v in graph if len(graph[v]) == 2]

distances = dict.fromkeys(corners, 0)
q = deque(corners)

while q:
    node = q.popleft()
    for neighbor in graph[node]:
        if neighbor not in distances:
            distances[neighbor] = distances[node] + 1
            q.append(neighbor)

center = max(distances, key=distances.get)
print(center)
