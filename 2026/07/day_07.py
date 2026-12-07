with open("2026/07/input.txt") as file:
    lines = [line.strip() for line in file]

coords = {}
unknown = []

for line in lines:
    if "is at" in line:
        loc = line.split(" ")[0]
        x, y = line.split(" ")[-1].split(",")
        coords[loc] = (int(x), int(y))
    else:
        unknown.append(line)

changes = float("inf")
while changes > 0:
    changes = 0
    new_unknown = []

    for line in unknown:
        if "from" in line and line.split(" ")[-1] in coords:
            dx, dy = [int(v) for v in line.split(" ")[2].split(",")]
            oldx, oldy = coords[line.split(" ")[-1]]
            coords[line.split(" ")[0]] = (oldx + dx, oldy + dy)
            changes += 1
        elif "between" in line and line.split(" ")[-1] in coords and line.split(" ")[-3] in coords:
            x1, y1 = coords[line.split(" ")[-1]]
            x2, y2 = coords[line.split(" ")[-3]]
            x = (x1 + x2) // 2
            y = (y1 + y2) // 2
            coords[line.split(" ")[0]] = (x, y)
            changes += 1
        else:
            new_unknown.append(line)

    unknown = new_unknown

print(f"Part One: {coords["SHOVEL"][0]},{coords["SHOVEL"][1]}")
