with open("2026/02/input.txt") as file:
    lines = file.readline().strip()

order = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
cur_pos, distance = 0, 0

for instruct in list(lines):
    new_pos = order[instruct]
    diff = new_pos - cur_pos

    if diff <= 0:
        diff += 6

    cur_pos = new_pos
    distance += diff

print(f"Part One: {distance}")
