import math
import sys
from collections import Counter

input = sys.stdin.read()

ids = input.splitlines()
counter = Counter(ids).most_common()

part1 = math.prod(int(n) for n, _ in counter[:3])
print(part1)

part2 = math.prod(int(n) for n, _ in counter[-3:])
print(part2)
