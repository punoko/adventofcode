import sys
from collections import deque
from collections.abc import Callable


def button_factory(button: str) -> Callable[[int], int]:
    s = button.strip("[]")
    if s.isdecimal():
        return lambda n, a=int(s): n * 10 + a
    if "*" in s:
        return lambda n, a=int(s[1]): n * a
    if "/" in s:
        return lambda n, a=int(s[1]): n // a
    if "->" in s:
        return lambda n, a=s[0], b=s[-1]: int(str(n).replace(a, b))
    if s == "oct":
        return lambda n: int(f"{n:o}")
    if s == "bksp":
        return lambda n: n // 10
    raise ValueError(button)


input = sys.stdin.read().strip()
BUTTONS = [button_factory(s) for s in input.split()]
MAX_PRESSES = 3
MAX_DISPLAY = 9999
part1 = set()
part2 = set()
queue = deque()
queue.append((0, 0))
while queue:
    number, presses = queue.popleft()
    if number in part2:
        continue
    if presses <= MAX_PRESSES:
        part1.add(number)
    part2.add(number)
    for button in BUTTONS:
        result = button(number)
        if result <= MAX_DISPLAY:
            queue.append((result, presses + 1))

print(sum(part1))
print(sum(part2))
