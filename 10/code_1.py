"""2025 Advent of Code Day 10 Part 1."""

import sys
from collections import deque


def bfs(target: int, actions: list[int]) -> int:
    """Return the minimum number of buttons to reach target."""
    q = deque[tuple[int, int, int]]()
    q.append((0, -1, 0))
    while q:
        state, last_action, length = q.popleft()
        for i in range(last_action + 1, len(actions)):
            new_state = state ^ actions[i]
            if new_state == target:
                return length + 1
            q.append((new_state, i, length + 1))

    return -1


def lights_to_int(lights: str) -> int:
    """Converts lights to an integer where .=0 and #=1."""
    return int(lights.strip("[]").replace(".", "0").replace("#", "1"), base=2)


def buttons_to_int(num_bits: int, buttons: str) -> int:
    """Converts buttons an integer where the specified positions are 1."""
    lights = list(map(int, buttons.strip("()").split(",")))
    out = 0
    for x in lights:
        out |= 0x01 << (num_bits - x - 1)
    return out


if __name__ == "__main__":
    total = 0
    for line in sys.stdin:
        data = line.strip().split()
        t = lights_to_int(data[0])
        btns = [
            buttons_to_int(len(data[0]) - 2, data[i])
            for i in range(1, len(data) - 1)
        ]
        total += bfs(t, btns)
    print(total)
