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
