import sys

input = sys.stdin.read().strip()

part1 = 0
current = 0
for c in input:
    next = "roygbv".index(c)
    dist = next - current
    if not dist > 0:
        dist += 6
    current = next
    part1 += dist

part2 = 6 * len(input) - 5
# this assumes none of the colors are absent from the input

print(part1)
print(part2)
