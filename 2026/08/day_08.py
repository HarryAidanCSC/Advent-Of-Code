import math

with open("2026/08/input.txt") as file:
    lines = [line.strip() for line in file]

seed = lines[0].split(" ")[1]
start = int(lines[1].split(": ")[1])
length = int(lines[2].split(": ")[1])
cum_len = start + length

n = 1
while len(seed) < cum_len:
    nxt = seed[n - 1 : n + n - 1][::-1]
    seed += nxt
    n += 1

print(f"Part One: {seed[start - 1 : cum_len - 1]}")

# Part Two
seed = lines[0].split(" ")[1]
offset = 100000000000000
part_two = ""
for i in range(length):
    pos0 = start + offset + i - 1
    while pos0 >= len(seed):
        m0 = pos0 - len(seed)
        n = (1 + math.isqrt(1 + 8 * m0)) // 2
        j = m0 - n * (n - 1) // 2
        pos0 = 2 * n - 2 - j
    part_two += seed[pos0]

print(f"Part Two: {part_two}")
