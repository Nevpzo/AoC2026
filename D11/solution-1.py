instructions = open("./AoC/2026/D11/input.txt").read().splitlines()

def run_instructions(instructions, acc=2026):
    env = {"acc": acc}

    for instruction in instructions:
        if "if" in instruction:
            instruction += " else acc"

        exec(instruction, {}, env)

    return env["acc"]


counter = 0

result = run_instructions(instructions, 2026)
print(result)
