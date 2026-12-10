with open("2026/09/input.txt") as file:
    lines = {(i, j): v for i, row in enumerate(file) for j, v in enumerate(row.strip())}
import sys

sys.setrecursionlimit(10_000)
DIRS = {
    (1, 0): {"|", "L", "J"},  # Connect to below
    (0, 1): {"7", "-", "J"},  # Connect to right,
    (-1, 0): {"|", "F", "7"},  # Connect to above
    (0, -1): {"-", "F", "L"},  # Connect to left}
}


# Find candidates
def get_neigh(i, j):
    inputs, invalid, inp = 0, 0, []
    for d, valid_options in DIRS.items():
        di, dj = d
        n = lines.get((i + di, j + dj))
        if n in valid_options:
            inputs += 1
            inp.append(1)
        elif n == ".":
            inp.append(2)
        elif n not in valid_options:
            invalid += 1
            inp.append(0)
        else:
            inp.append("Error")
    return inputs, invalid, inp


# Fix where there are 2 invalid
def fix_invalid(inp):
    is_below, is_right, is_above, is_left = (x != 0 for x in inp)
    if is_below and is_above:
        return "|"
    elif is_right and is_left:
        return "-"
    elif is_below and is_right:
        return "F"
    elif is_below and is_left:
        return "7"
    elif is_above and is_right:
        return "L"
    elif is_above and is_left:
        return "J"
    else:
        raise ValueError("Idk!!")


def fix_valid(inp):
    is_below, is_right, is_above, is_left = (x == 1 for x in inp)
    if is_below and is_above:
        return "|"
    elif is_right and is_left:
        return "-"
    elif is_below and is_right:
        return "F"
    elif is_below and is_left:
        return "7"
    elif is_above and is_right:
        return "L"
    elif is_above and is_left:
        return "J"
    else:
        raise ValueError("Idk!!")


while True:
    changes = 0
    for key, value in lines.items():
        if value != ".":
            continue
        a, b, c = get_neigh(key[0], key[1])
        pos_moves = 4 - a - b
        # print(f"Key: {key} has {a} in and {b} invalid with {c} with {pos_moves} possible moves")
        if b == 2:
            new_elem = fix_invalid(c)
            lines[key] = new_elem
            changes += 1
        elif a == 2:
            new_elem = fix_valid(c)
            lines[key] = new_elem
            changes += 1

    if changes == 0:
        break


def format_lines():
    max_x = max(x for x, _ in lines.keys())
    max_y = max(y for _, y in lines.keys())
    print("-" * max_x * 2)
    for y in range(max_y + 1):
        l = ""
        for x in range(max_x + 1):
            l += lines[(y, x)]
        print("|", l, "|")
    print("-" * max_x * 2)


# format_lines()

COST = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


def calc_cost():
    total_cost = 0
    for k, v in lines.items():
        ms = COST.get(v)
        if ms:
            pos = 1 + k[0] + (1000 * k[1])
            total_cost += ms * pos
    return total_cost


print(f"Part One: {calc_cost()}")


# Part Two
# If we are not connected to this coord, what could we be
ALL = {"|", "-", "7", "F", "J", "L"}
DIR_OPTS = list(zip(DIRS.items(), [{"|", "F", "7"}, {"-", "F", "L"}, {"|", "J", "L"}, {"-", "J", "7"}]))


def determine_candidate(key, lines):
    cands = set(ALL)
    for ((di, dj), valid), opts in DIR_OPTS:
        v = lines.get((key[0] + di, key[1] + dj))
        if v in valid:
            cands &= opts
        elif v != ".":
            cands -= opts
        if not cands:
            break
    return cands


def get_mrv(lines):
    key, best, unsolved = None, None, 0
    for k, v in lines.items():
        if v == ".":
            unsolved += 1
            cands = determine_candidate(k, lines)
            if best is None or len(cands) < len(best):
                key, best = k, cands
                if len(cands) == 0:
                    break
    return key, best, unsolved


PIPE_DIRS = {
    "|": {(1, 0), (-1, 0)},
    "-": {(0, 1), (0, -1)},
    "F": {(1, 0), (0, 1)},
    "7": {(1, 0), (0, -1)},
    "L": {(-1, 0), (0, 1)},
    "J": {(-1, 0), (0, -1)},
}


def loop_size(start, lines):
    seen, stack = set(), [start]
    while stack:
        k = stack.pop()
        if k in seen:
            continue
        v = lines.get(k)
        if v not in PIPE_DIRS:
            return None
        seen.add(k)
        for di, dj in PIPE_DIRS[v]:
            stack.append((k[0] + di, k[1] + dj))
    return len(seen)


N_PIPES = sum(v != "#" for v in lines.values())


def dfs(lines):
    next_key, cands, n_unsolved = get_mrv(lines)
    if n_unsolved == 0:
        return lines
    if not cands:
        return None
    for cand in cands:
        lines[next_key] = cand
        size = loop_size(next_key, lines)
        if size is None or size == N_PIPES:
            result = dfs(lines)
            if result is not None:
                return result
        lines[next_key] = "."
    return None


lines = dfs(lines)
print(f"Part Two: {calc_cost()}")
