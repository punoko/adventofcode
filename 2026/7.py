import sys
from collections import defaultdict


def coordinates(xy: str) -> complex:
    x, y = xy.split(",")
    return complex(int(x), int(y))


def parse(line: str) -> dict:
    match line.split():
        case a, _, "at", xy:
            return {a: 1, 0: coordinates(xy)}
        case a, _, xy, "from", b:
            return {a: 1, b: -1, 0: coordinates(xy)}
        case a, _, "between", b, _, c:
            return {a: 2, b: -1, c: -1}
        case _:
            raise ValueError


lines = sys.stdin.read().splitlines()
EQUATIONS = [defaultdict(float, parse(line)) for line in lines]
for eq in EQUATIONS:
    loc = next(k for k in eq if k and eq[k])
    coef = eq[loc]
    for k in eq:
        eq[k] /= coef
    for other in EQUATIONS:
        if other != eq and other.get(loc):
            coef = other[loc]
            for k in eq:
                other[k] -= eq[k] * coef

for part in "SHOVEL", "X":
    xy = next(eq[0] for eq in EQUATIONS if eq.get(part))
    print(f"{xy.real:n},{xy.imag:n}")
