import sys

lines = sys.stdin.read().splitlines()
SEED, _start, _length = [s.split()[-1] for s in lines]
P1_START = int(_start) - 1
P2_START = P1_START + 100000000000000
LENGTH = int(_length)

# guess how many steps are needed to build a long enough string
# do not actually build the string because it's way too big
n = 0
pos = len(SEED)
while pos < P2_START + LENGTH:
    n += 1
    pos += n

# we don't have to build the string all the way to the destination
# if we can get the substring copied at the nth step, we can just reverse it
src_start = n - 1
src_end = 2 * n - 1
dst_start = pos - n
dst_end = pos

# build a string long enough to include the source range
n = 0
pos = len(SEED)
string = SEED
while pos < src_end:
    n += 1
    pos += n
    src = string[n - 1 : 2 * n - 1][::-1]
    string = string + src

part1 = string[P1_START : P1_START + LENGTH]
print(part1)

if dst_start > P2_START:
    err = "password starts before dst range"
    raise ValueError(err)
# password is contained within the destination range
# just reverse the source
offset = P2_START - dst_start
part2 = string[src_start:src_end][::-1][offset : offset + LENGTH]
print(part2)
