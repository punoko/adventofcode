import sys
from collections import defaultdict

input = sys.stdin.read()

L1 = defaultdict(set)
for line in input.splitlines():
    id, others = line.split("-")
    id = int(id)
    others = [int(o) for o in others.split(",")]
    L1[id].update(set(others))
    for o in others:
        L1[o].add(id)
L2 = {k: v.copy() for k, v in L1.items()}

while len(L1) > 1:
    to_remove = {k: v for k, v in L1.items() if len(v) < 4}
    for k, v in to_remove.items():
        del L1[k]
        for i in v:
            L1[i].remove(k)
print(part1 := L1.popitem()[0])

GRID = []
angles = {k for k, v in L2.items() if len(v) == 2}
border = {k for k, v in L2.items() if len(v) < 4}
start = min(angles)
right = min(L2.pop(start))
row = [start, right]
while right not in angles:
    r = L2.pop(right)
    right = (r & border - set(row)).pop()
    row.append(right)
L2.pop(right)
GRID.append(row)
size = len(row)
while L2:
    row = []
    for i in range(size):
        n = next(k for k, v in L2.items() if GRID[-1][i] in v)
        L2.pop(n)
        row.append(n)
    GRID.append(row)

TARGET = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}


def flipped(grid: list) -> list:
    return grid[::-1]


def rotated(grid: list, degrees: int) -> list:
    tmp = grid
    for _ in range(degrees // 90 % 4):
        tmp = [row[::-1] for row in zip(*tmp, strict=True)]
    return tmp


def coords(grid: list) -> dict:
    res = {}
    for r in range(size):
        for c in range(size):
            n = grid[r][c]
            if n in (1, 2, 3, 2026):
                res[n] = (r, c)
    return res


grid = GRID
for angle in (0, 90, 180, 270):
    for grid in GRID, flipped(GRID):
        g = rotated(grid, angle)
        c = coords(g)
        xx = TARGET[1][0] - c[1][0]
        yy = TARGET[1][1] - c[1][1]
        tr = {}
        for i in (1, 2, 3):
            tr[i] = (c[i][0] + xx, c[i][1] + yy)
        if TARGET[1] == tr[1] and TARGET[2] == tr[2] and TARGET[3] == tr[3]:
            x_2026 = c[2026][0] + xx
            y_2026 = c[2026][1] + yy
            print(f"{x_2026},{y_2026}")
