import re

with open("2026/05/input.txt") as file:
    lines = [re.sub(r"\[|\]", "", line.strip()) for line in file.readlines()[0].split(" ")]


def f(prev_num, cmd):
    if cmd.isdigit():
        return int(str(prev_num) + cmd)
    elif cmd.startswith("*"):
        return prev_num * int(cmd[1:])
    elif cmd.startswith("/"):
        return prev_num // int(cmd[1:])
    elif "->" in cmd:
        num_a, num_b = cmd.split("->")
        return int(re.sub(num_a, num_b, str(prev_num)))
    elif cmd == "oct":
        return int(format(prev_num, "o"))
    elif cmd == "bksp":
        return prev_num // 10


part_one = {0: 0}
stack = [(0, 0)]

while stack:
    cur_num, btn_presses = stack.pop()

    for cmd in lines:
        new_num = f(cur_num, cmd)
        if part_one.get(new_num, float("inf")) > btn_presses:
            part_one[new_num] = btn_presses + 1
            if btn_presses + 1 < 3:
                stack.append((new_num, btn_presses + 1))

print(f"Part One: {sum(part_one.keys())}")
