with open("2026/11/input.txt") as file:
    lines = [line.strip() for line in file]

acc = 2026


def eval_exp(line, acc):
    a, b, c = line.split(" = ")[1].split(" ")
    if a == "acc":
        acc += int(c) if b == "+" else -int(c)
    else:
        acc = int(a) + acc if b == "+" else int(a) - acc
    return acc


for line in lines:
    if "if" in line:
        eq, cond = line.split(" if ")
        if eval(cond):
            acc = eval_exp(eq, acc)
    else:
        acc = eval_exp(line, acc)

print(f"Part One: {acc}")
