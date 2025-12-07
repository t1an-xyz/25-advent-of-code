"""2025 Advent of Code Day 7 Part 1."""

import sys
from typing import Iterator


def count_splits(diagram: Iterator[str]) -> int:
    """Return the number of splits."""
    beams = set[int]()
    for i, ch in enumerate(next(diagram)):
        if ch == "S":
            beams.add(i)
            break

    num_splits = 0
    for line in diagram:
        for i, ch in enumerate(line):
            if ch == "^" and i in beams:
                num_splits += 1
                beams.remove(i)
                beams.add(i - 1)
                beams.add(i + 1)

    return num_splits


if __name__ == "__main__":
    print(count_splits(sys.stdin))
