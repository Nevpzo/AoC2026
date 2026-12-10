barcodes = [bar for bar in open("./AoC/2026/D4/input.txt").read().splitlines()]

barcode = ""
for i in barcodes:
    barcode += i

def find_instruction(bar):
    for k in range(1, len(bar) + 1):
        instruction = ["?"] * k
        valid = True

        for i, c in enumerate(bar):
            if c == '?':
                continue

            j = i % k

            if instruction[j] == '?':
                instruction[j] = c

            elif instruction[j] != c:
                valid = False
                break

        if valid:
            return "".join(c if c != "?" else "r" for c in instruction)

instructions = [find_instruction(bar) for bar in barcodes]

print(len(find_instruction(barcode)))
print(sum(len(i) for i in instructions))
