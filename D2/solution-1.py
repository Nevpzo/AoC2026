
waypoints = "roygbv"
program = open("./AoC/2026/D2/input.txt").read().strip()
print(program[:10])

def find_next(arr, pos, e):
    for i in range(1, len(arr) + 1):
        if arr[(pos + i) % len(arr)] == e:
            return i

def follow_robot(waypoints, pos, text=""):
    print(waypoints)
    print(" " * pos + "^", text)

pos = 0
total_dist = 0

for p in program:
    dist = find_next(waypoints, pos, p)

    total_dist += dist
    pos = (pos + dist) % len(waypoints)

    # follow_robot(waypoints, pos, text=f'{dist}, {total_dist}')

print("Total distance:", total_dist)
