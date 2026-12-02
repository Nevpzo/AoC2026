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

    # follow_robot(waypoints, pos, text=f'{dist}, {total_dist}')

# print("Optimised program:", optimised)
print("Total distance:", total_dist)
