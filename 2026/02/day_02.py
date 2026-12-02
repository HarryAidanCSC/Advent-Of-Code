from collections import Counter

with open("2026/02/input.txt") as file:
    lines = file.readline().strip()

order = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
cur_pos, part_one = 0, 0

for instruct in list(lines):
    new_pos = order[instruct]
    diff = new_pos - cur_pos
    if diff <= 0:
        diff += 6
    cur_pos = new_pos
    part_one += diff

# Part Two
counter = Counter(lines)
part_two, prev_key = 0, "r"
perf_order = ["r"] + list(order.keys())[1:][::-1]


for key in perf_order:
    if key not in counter:
        continue

    part_two += (counter[key] - 1) * 6
    distance_diff = 6 if key == prev_key else (6 - order[prev_key] + order[key]) % 6
    part_two += distance_diff
    prev_key = key


print(f"Part One: {part_one}")
print(f"Part Two: {part_two}")
