import sys

input = sys.stdin.read()
part1 = 0
part2 = 0

INSTRUCTIONS = {}
SOLVED = {}


def recurse(target: str) -> tuple[int, int]:
    i = INSTRUCTIONS[target]
    res = None
    if target in SOLVED:
        print(target, "already solved")
        return SOLVED[target]
    if "at" in i:
        a, b = i[-1].split(",")
        print(target, "at", a, b)
        res = int(a), int(b)
        SOLVED[target] = res
        return res
    if "from" in i:
        aa, bb = i[1].split(",")
        a, b = recurse(i[-1])
        print(target, aa, bb, "from", a, b)
        res = a + int(aa), b + int(bb)
        SOLVED[target] = res
        return res
    if "between" in i:
        a, b = recurse(i[2])
        c, d = recurse(i[4])
        print(target, "between", a, b, "and", c, d)
        res = (c - a) // 2 + a, (d - b) // 2 + b
        SOLVED[target] = res
        return res
    raise ValueError


for line in input.splitlines():
    tag, message = line.split(maxsplit=1)
    INSTRUCTIONS[tag] = message.split()

part1 = recurse("SHOVEL")
print(part1)
