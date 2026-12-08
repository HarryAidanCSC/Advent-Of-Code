from collections import defaultdict
from collections import deque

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
## Part Two
adj_coords = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
corners = [k for k, v in edges.items() if len(v) == 2]
cur = corners[0]
line = [cur]
break_flag = False
while not break_flag:
    for n in edges[cur]:
        if n not in line and len(edges[n]) == 3:
            line.append(n)
            cur = n
            break
        elif n not in line and len(edges[n]) == 2:
            line.append(n)
            cur = n
            break_flag = True
            break


def bfs(start):
    queue = deque()
    queue.append((start, 0))
    visited = {start: 0}

    while queue:
        coord, cost = queue.pop()
        new_cost = cost + 1
        for neighbour in edges[coord]:
            if neighbour in visited:
                continue
            else:
                visited[neighbour] = new_cost
                queue.appendleft((neighbour, new_cost))

    return visited


def get_cands(id, visited):
    possible_candidates = set()
    x, y = 0, visited[id]
    ox, oy = adj_coords[id]
    while y >= 0:
        possible_candidates.add((ox + x, oy + y))
        possible_candidates.add((ox - x, oy + y))
        possible_candidates.add((ox + x, oy - y))
        possible_candidates.add((ox - x, oy - y))
        x += 1
        y -= 1
    return possible_candidates


cornerz = dict()
is_x, is_y = set(), set()
for corner in line:
    visited = bfs(corner)
    cand = [get_cands(id, visited) for id in adj_coords]
    result = cand[0] & cand[1] & cand[2]
    if len(result) == 1:
        is_x.add(min(result)[0])
        is_y.add(min(result)[1])
    cornerz[corner] = result


if len(is_x) == 1:
    for k, vals in cornerz.items():
        coo = [v for v in list(vals) if v[0] == min(is_x)][0]
        adj_coords[k] = coo
elif len(is_y) == 1:
    for k, vals in cornerz.items():
        coo = [v for v in list(vals) if v[1] == min(is_y)][0]
        adj_coords[k] = coo


visited = bfs("2026")
cand = [get_cands(id, visited) for id in adj_coords]

print(f"Part Two: {min(set.intersection(*cand))}")
