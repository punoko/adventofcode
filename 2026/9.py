import sys

input = sys.stdin.read()
G = [list(s) for s in input.splitlines()]
R = len(G)
C = len(G[0])
TILES = {
    #     u, d, l, r
    "#": (0, 0, 0, 0),
    "|": (1, 1, 0, 0),
    "-": (0, 0, 1, 1),
    "F": (1, 0, 1, 0),
    "7": (1, 0, 0, 1),
    "L": (0, 1, 1, 0),
    "J": (0, 1, 0, 1),
    ".": (".", ".", ".", "."),
}


def get_neighbors(r: int, c: int) -> tuple:
    up = 0 if r == 0 else TILES[G[r - 1][c]][0]
    down = 0 if r == R - 1 else TILES[G[r + 1][c]][1]
    left = 0 if c == 0 else TILES[G[r][c - 1]][2]
    right = 0 if c == C - 1 else TILES[G[r][c + 1]][3]
    return up, down, left, right


def guess_tile(neighbors: tuple) -> str | None:
    match neighbors:
        case (_, _, 0, 0) | (1, 1, _, _):
            return "|"
        case (0, 0, _, _) | (_, _, 1, 1):
            return "-"
        case (0, _, 0, _) | (_, 1, _, 1):
            return "F"
        case (0, _, _, 0) | (_, 1, 1, _):
            return "7"
        case (_, 0, 0, _) | (1, _, _, 1):
            return "L"
        case (_, 0, _, 0) | (1, _, 1, _):
            return "J"


while True:
    changed = False
    for r in range(R):
        for c in range(C):
            if G[r][c] != ".":
                continue
            neighbors = get_neighbors(r, c)
            tile = guess_tile(neighbors)
            if tile:
                G[r][c] = tile
                changed = True
    if not changed:
        break

TIME = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}
part1 = 0
for r in range(R):
    for c in range(C):
        factor = 1 + r + 1000 * c
        part1 += TIME.get(G[r][c], 0) * factor


# for row in G:
#     print("".join(row))

print(part1)
