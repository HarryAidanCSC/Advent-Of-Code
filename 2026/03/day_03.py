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


## Part Two


def at(i, j):
    return 0 <= i < len(lines) and 0 <= j < len(lines[0]) and lines[i][j] == "#"


part_two = part_one
for i, row in enumerate(lines[:-1]):
    for j, val in enumerate(row[:-1]):
        if val != "#":
            continue

        for di in range(1, len(lines) - i):
            for dj in range(1, len(row) - j):
                ni, nj = i + di, j + dj
                if at(ni, nj):
                    ni -= dj
                    nj += di
                    if at(ni, nj):
                        ni -= di
                        nj -= dj
                        if at(ni, nj):
                            part_two += 1

print(f"Part One: {part_one}")
print(f"Part Two: {part_two}")
