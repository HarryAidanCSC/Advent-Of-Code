with open("2026/03/input.txt") as file:
    lines = [line.strip() for line in file]


part_one = 0
for i, row in enumerate(lines[:-1]):
    max_size = len(row) - i
    for j, val in enumerate(row[:-1]):
        if val != "#":
            continue
        max_size = min(max_size, len(lines) - j)
        for n in range(1, max_size):
            if lines[i][n + j] == "#" and lines[i + n][j] == "#" and lines[i + n][j + n] == "#":
                part_one += 1


print(f"Part One: {part_one}")
