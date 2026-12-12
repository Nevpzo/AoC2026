import re
instructions = open("./AoC/2026/D11/input.txt").read().splitlines()

reversed = instructions[::-1]

ranges = [(2026, 2026)]

for line in reversed:
    instr, cond = None, None
    if "if" in line:
        instr, cond = line.split(' if ')
        instr = instr.split(' = ')[1]
    else:
        instr = line.split(' = ')[1]

    # Get numbers from the line
    n = int(re.search(r"-?\d+", instr).group())
    m = int(re.search(r"-?\d+", cond).group()) if cond != None else 0

    new_range = []
    for low, high in ranges:
        if cond is None:
            if "acc +" in instr:
                new_range.append((low-n, high-n))

            elif "- acc" in instr:
                new_range.append((n-high, n-low))

        else:
            if "acc +" in instr:
                lo, hi = low-n, high-n

            elif "- acc" in instr:
                lo, hi = n-high, n-low

            # Condition ran: keep only values that satisfy the condition
            if "<" in cond:
                new_range.append((lo, min(hi, m-1)))
            elif ">" in cond:
                new_range.append((max(lo, m+1), hi))

            # Condition ignored: acc doesn't change. Keep only values that don't satisfy the condition
            if "<" in cond:
                new_range.append((max(low, m), high))
            elif ">" in cond:
                new_range.append((low, min(high, m)))

    ranges = []
    for low, high in sorted(new_range):
        if low > high:
            continue 
        if ranges and low <= ranges[-1][1] + 1:
             ranges[-1] = (ranges[-1][0], max(ranges[-1][1], high))
        else:
             ranges.append((low, high))

    # print('->', ranges)

length = 0
for low, high in ranges:
    length += high - low + 1
print(length)
