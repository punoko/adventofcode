import sys

input = sys.stdin.read()
part1 = 0
part2 = 0

GRID = input.splitlines()
SIZE = len(GRID)
TREE = "#"

for r in range(SIZE - 1):
    for c in range(SIZE - 1):
        if GRID[r][c] != TREE:
            continue
        for i in range(SIZE - r):
            if i > c:
                continue
            for j in range(1, SIZE - c):
                try:
                    if (
                        GRID[r + i][c + j] == TREE
                        and GRID[r + j][c - i] == TREE
                        and GRID[r + i + j][c - i + j] == TREE
                    ):
                        if i == 0:
                            part1 += 1
                        part2 += 1
                except IndexError:
                    continue

print(part1)
print(part2)
