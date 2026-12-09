import math
import sys

lines = sys.stdin.read().splitlines()
SEED_STR, _start, _length = [s.split()[-1] for s in lines]
SEED_LEN = len(SEED_STR)
PW_START = int(_start) - 1
PW_LENGTH = int(_length)


def get_char(i: int) -> str:
    if i < SEED_LEN:
        return SEED_STR[i]
    # after n steps the string has n(n+1)//2 more characters
    # guess n so that i was written during the nth step
    n = math.isqrt(2 * (i - SEED_LEN))  # very fast
    while i >= SEED_LEN + n * (n + 1) // 2:
        n += 1
    dst_idx = SEED_LEN + n * (n + 1) // 2
    src_idx = n - 1
    j = src_idx + dst_idx - i - 1
    return get_char(j)


def get_password(offset: int) -> str:
    password = [get_char(PW_START + offset + i) for i in range(PW_LENGTH)]
    return "".join(password)


print(get_password(0))  # part1
print(get_password(100000000000000))  # part2
