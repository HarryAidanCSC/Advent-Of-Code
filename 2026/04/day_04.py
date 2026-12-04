import math

with open("2026/04/input.txt") as file:
    lines = [line.strip() for line in file]


def func(line):
    for i in range(1, len(line) + 1):
        d = [line[x * (i) : min(i + x * i, len(line))] for x in range(math.ceil(len(line) / i))]
        if all(len({item[s] for item in d if len(item) > s and item[s] != "?"}) in (0, 1) for s in range(i)):
            return i


print(f"Part One: {sum(func(line) for line in lines)}")
print(f"Part Two: {func(''.join(lines))}")
