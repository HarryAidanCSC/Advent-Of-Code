import numpy as np

with open("2026/07/input.txt") as file:
    lines = [line.strip() for line in file]

coords = {}
rels = []

for line in lines:
    l = line.split(" ")
    if "is at" in line:
        x, y = map(int, l[-1].split(","))
        coords[l[0]] = (int(x), int(y))
    elif "between" in line:
        rels.append(("between", l[0], l[-3], l[-1]))
    else:
        dx, dy = map(int, l[2].split(","))
        rels.append(("from", l[0], l[-1], (dx, dy)))


names = {n for r in rels for n in r[1:3]} | {r[3] for r in rels if r[0] == "between"}
idx = {n: i for i, n in enumerate(names)}


def solve(axis):
    A, b = [], []
    for r in rels:
        row, rhs = np.zeros(len(names)), 0.0
        if r[0] == "from":
            terms, rhs = [(r[1], 1), (r[2], -1)], r[3][axis]
        else:
            terms = [(r[1], 2), (r[2], -1), (r[3], -1)]
        for n, c in terms:
            if n in coords:
                rhs -= c * coords[n][axis]
            else:
                row[idx[n]] += c
        A.append(row)
        b.append(rhs)
    sol, _, _, _ = np.linalg.lstsq(np.array(A), np.array(b))
    return sol


xs, ys = solve(0), solve(1)
coords = dict(coords)
for n, i in idx.items():
    coords[n] = (round(xs[i]), round(ys[i]))

print(f"Part One: {coords['SHOVEL'][0]},{coords['SHOVEL'][1]}")
print(f"Part Two: {coords['X'][0]},{coords['X'][1]}")
