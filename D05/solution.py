from itertools import product

buttons = ["*7", "*9", "bksp", "0->9", "/3", "1->9", "oct", "3", "5"]

def press_buttons(base, inputs):
    for i in inputs:
        if len(i) == 1:
            base = base + str(i) if base != "0" else str(i)
        elif "->" in i:
            base = base.replace(str(i[0]), str(i[-1]))
        elif "*" in i:
            base = str(int(base) * int(i[1]))
        elif "/" in i:
            base = str(int(base) // int(i[1]))
        elif i == "bksp":
            base = base[:-1] if len(base) > 1 else "0"
        elif i == "oct":
            base = format(int(base), 'o')
    return base

reached = {0}
for n in range(1, 4):
    for seq in product(buttons, repeat=n):
        reached.add(int(press_buttons("0", seq)))
print("p1:", sum(reached))

reached = {"0"}
todo = {"0"}

while todo:
    base = todo.pop()

    for button in buttons:
        result = press_buttons(base, [button])

        if len(result) > 4:
            result = base

        if result not in reached:
            reached.add(result)
            todo.add(result)

print("p2:", sum({int(x) for x in reached}))
