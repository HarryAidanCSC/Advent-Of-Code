from collections import Counter
import math

with open("2026/01/input.txt", "r") as file:
    lines = [int(line.strip()) for line in file]

# Part One
print(f"Part One: {math.prod([v[0] for v in Counter(lines).most_common(3)])}")
