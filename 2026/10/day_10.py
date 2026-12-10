from collections import deque
from functools import lru_cache
import math

with open("2026/10/input.txt") as file:
    lines = [grid.splitlines() for grid in file.read().strip().split("\n\n")]


def solve_grid(grid):
    robots = []
    shelters = []

    for i, row in enumerate(grid):
        for j, val in enumerate(row):
            if val == "@":
                robots.append((i, j))
            elif val == "S":
                shelters.append((i, j))

    def bfs(start):
        queue = deque([(start, 0)])
        seen = {start}
        distances = {}

        while queue:
            (i, j), cost = queue.popleft()

            if grid[i][j] == "S":
                distances[(i, j)] = cost

            for di, dj in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                ni, nj = i + di, j + dj

                if not (0 <= ni < len(grid) and 0 <= nj < len(grid[ni])):
                    continue

                if (ni, nj) in seen or grid[ni][nj] == "#":
                    continue

                seen.add((ni, nj))
                queue.append(((ni, nj), cost + 1))

        return distances

    distances = [bfs(robot) for robot in robots]

    @lru_cache(None)
    def dp(robot_index, used):
        if robot_index == len(robots):
            return 0

        best = math.inf

        for j, shelter in enumerate(shelters):
            if used & (1 << j):
                continue

            if shelter not in distances[robot_index]:
                continue

            cost = distances[robot_index][shelter]

            best = min(best, cost + dp(robot_index + 1, used | (1 << j)))

        return best

    return dp(0, 0)


print(f"Part One: {math.prod(solve_grid(grid) for grid in lines)}")
