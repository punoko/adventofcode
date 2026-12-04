import sys

input = sys.stdin.read().splitlines()


def solve(barcode: str) -> int:
    for num in range(1, len(barcode) + 1):
        options = [set() for _ in range(num)]
        for i, color in enumerate(barcode):
            if color != "?":
                options[i % num].add(color)
        if not any(len(o) > 1 for o in options):
            return num
    raise ValueError


part1 = 0
for barcode in input:
    part1 += solve(barcode)
print(part1)

part2 = solve("".join(input))
print(part2)
