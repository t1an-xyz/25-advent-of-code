"""2025 Advent of Code Day 7 Part 2."""

import sys
from typing import Iterator
from collections import defaultdict


def count_timelines(diagram: Iterator[str]) -> int:
    """Return number of timelines."""
    beams = defaultdict[int, int](int)
    for i, ch in enumerate(next(diagram)):
        if ch == "S":
            beams[i] = 1
            break

    num_timelines = 1
    for line in diagram:
        for i, ch in enumerate(line):
            if ch == "^" and beams[i]:
                num_timelines += beams[i]
                beams[i - 1] += beams[i]
                beams[i + 1] += beams[i]
                beams[i] = 0
    return num_timelines


if __name__ == "__main__":
    print(count_timelines(sys.stdin))
