import sys
from collections import defaultdict

LIGHTS: dict[int, set[int]] = defaultdict(set)
input = sys.stdin.read()
for line in input.splitlines():
    id, others = line.split("-")
    id = int(id)
    others = [int(o) for o in others.split(",")]
    LIGHTS[id].update(set(others))
    for o in others:
        LIGHTS[o].add(id)

GRID: list[list[int]] = []
border = {k for k, v in LIGHTS.items() if len(v) < 4}  # noqa:PLR2004
angles = {k for k, v in LIGHTS.items() if len(v) == 2}  # noqa:PLR2004
current = angles.pop()
neighbors = LIGHTS.pop(current)
row = [current]
seen = {current}
while current not in angles:
    current = (neighbors & border - seen).pop()
    neighbors = LIGHTS.pop(current)
    row.append(current)
    seen.add(current)
GRID.append(row)
size = len(row)
while LIGHTS:
    row = []
    for i in range(size):
        current = next(k for k, v in LIGHTS.items() if GRID[-1][i] in v)
        LIGHTS.pop(current)
        row.append(current)
    GRID.append(row)

part1 = GRID[size // 2][size // 2]
print(part1)

TARGET = {}
TARGET[1] = (47, 30)
TARGET[2] = (29, 59)
TARGET[3] = (56, 35)
grid = GRID
part2 = None
for _flip in range(2):
    grid.reverse()  # flip
    for _rotation in range(4):
        grid = [row[::-1] for row in zip(*grid, strict=True)]  # rotate
        coords = {}
        for r in range(size):
            for c in range(size):
                n = grid[r][c]
                if n in (1, 2, 3, 2026):
                    coords[n] = (r, c)
        offset_0 = TARGET[1][0] - coords[1][0]
        offset_1 = TARGET[1][1] - coords[1][1]
        translated = {}
        for i in (1, 2, 3):
            translated[i] = (coords[i][0] + offset_0, coords[i][1] + offset_1)
        if translated == TARGET:
            part2_0 = coords[2026][0] + offset_0
            part2_1 = coords[2026][1] + offset_1
            part2 = f"{part2_0},{part2_1}"
            break
    if part2:
        break
print(part2)
