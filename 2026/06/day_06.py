from collections import defaultdict

with open("2026/06/input.txt") as file:
    lines = map(str.strip, file.readlines())

edges = defaultdict(list)
for line in lines:
    l = line.split("-")
    for a in l[0].split(","):
        for b in l[1].split(","):
            edges[a].append(b)
            edges[b].append(a)

# Do first pass
seen, next = set(), set()
for k, v in edges.items():
    if len(v) in {2, 3}:
        seen.add(k)
        next |= set(v)
next -= seen
while len(next) > 1:
    new_next = set()
    for n in next:
        for move_option in edges[n]:
            if move_option not in seen:
                new_next.add(move_option)

    seen |= next
    next = new_next

print(f"Part One: {next}")
