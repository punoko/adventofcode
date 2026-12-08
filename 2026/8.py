import sys

seed, start, length = [s.split()[-1] for s in sys.stdin.read().splitlines()]
start = int(start)
length = int(length)

step = 0
while len(seed) < start + length:
    add = seed[step : 2 * step + 1][::-1]
    print(f"{seed=}")
    print(f"{add=}")
    seed = seed + add
    step += 1

part1 = seed[start - 1 : start + length - 1]
print(part1)
