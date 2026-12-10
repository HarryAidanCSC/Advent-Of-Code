from collections import deque
import math

with open("2026/10/input.txt") as file:
    lines = [line.split("\n") for line in file.read().split("\n\n")]


def solve_grid(grid):
    START, GOAL, NAH = "@", "S", "#"
    start = []
    for i, row in enumerate(grid):
        for j, val in enumerate(row):
            if val == START:
                start.append((i, j))

    all_robots = 0
    for starting in start:
        queue = deque()
        queue.appendleft((starting, 0))
        seen = {starting}
        break_flag = False
        while queue and not break_flag:
            ij, cost = queue.pop()
            i, j = ij

            for di, dj in [(1, 0), (0, 1), (-1, 0), (-0, -1)]:
                val = grid[i + di][j + dj]
                if (i + di, j + dj) in seen:
                    continue
                if val == NAH:
                    continue
                elif val == GOAL:
                    break_flag = True
                    all_robots += cost + 1
                    break

                queue.appendleft(((i + di, j + dj), cost + 1))
                seen.add((i + di, j + dj))
    return all_robots


print(f"Part One: {math.prod(solve_grid(grid) for grid in lines)}")
