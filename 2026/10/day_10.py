from collections import deque
import math
from heapq import heappush, heappop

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


# Part Two
def part_two_solve(grid):

    START, GOAL, NAH = "@", "S", "#"
    start = []
    goals = []

    for i, row in enumerate(grid):
        for j, val in enumerate(row):
            if val == START:
                start.append((i, j))
            if val == GOAL:
                goals.append((i, j))
    distances = {}

    for goal in goals:
        queue = deque([(goal, 0)])
        seen = {goal}

        while queue:
            (i, j), cost = queue.popleft()

            distances[(i, j)] = min(distances.get((i, j), math.inf), cost)

            for di, dj in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                ni, nj = i + di, j + dj

                if not (0 <= ni < len(grid) and 0 <= nj < len(grid[ni])):
                    continue

                if (ni, nj) in seen or grid[ni][nj] == NAH:
                    continue

                seen.add((ni, nj))
                queue.append(((ni, nj), cost + 1))

    def heuristic(positions):
        return max(distances.get(pos, float("inf")) for pos in positions)

    start = tuple(start)
    queue = []
    heappush(queue, (heuristic(start), 0, start))
    seen = {start: 0}

    while queue:
        _, cost, positions = heappop(queue)

        if cost != seen[positions]:
            continue

        if all(grid[i][j] == GOAL for i, j in positions):
            return cost

        for di, dj in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
            new_positions = []
            for i, j in positions:
                ni, nj = i + di, j + dj
                if grid[ni][nj] != NAH:
                    new_positions.append((ni, nj))
                else:
                    new_positions.append((i, j))

            new_positions = tuple(new_positions)
            if cost + 1 >= seen.get(new_positions, math.inf):
                continue
            seen[new_positions] = cost + 1
            heappush(queue, (cost + 1 + heuristic(new_positions), cost + 1, new_positions))

    return None


print(f"Part Two: {math.prod(part_two_solve(grid) for grid in lines)}")  # type: ignore
