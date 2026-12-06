import sys
from collections import defaultdict

input = sys.stdin.read()
part1 = 0
part2 = 0

LIGHTS = defaultdict(set)

for line in input.splitlines():
    l, con = line.split("-")
    others = con.split(",")
    LIGHTS[l].update(set(others))
    for o in others:
        LIGHTS[o].add(l)


while len(LIGHTS) > 1:
    remove = {k: v for k, v in LIGHTS.items() if len(v) < 4}
    for k, v in remove.items():
        del LIGHTS[k]
        for i in v:
            LIGHTS[i].remove(k)
part1, _ = LIGHTS.popitem()

print(part1)
print(part2)
