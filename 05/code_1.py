"""Day 5 Part 1."""

import sys
import bisect
from typing import Iterable


# pylint: disable=redefined-outer-name
def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:
    """Sort and merge intervals."""
    intervals.sort(key=lambda x: x[1])
    out = [list(intervals[0])]
    for i in range(1, len(intervals)):
        a, b = intervals[i]
        if a <= out[-1][1]:
            while a <= out[-1][0]:
                out.pop()
            if out[-1][1] < a:
                out.append([a, b])
            else:
                out[-1][1] = b
                out[-1][0] = min(out[-1][0], a)
        else:
            out.append([a, b])
    return out


def count_fresh(intervals: list[list[int]], available: Iterable[int]) -> int:
    """Count the number of available ingredients that are also fresh."""
    num_fresh = 0
    for x in available:
        idx = bisect.bisect_left(intervals, x, key=lambda x: x[1])
        if (
            idx < len(intervals)
            and intervals[idx][0] <= x <= intervals[idx][1]
        ):
            num_fresh += 1
    return num_fresh


if __name__ == "__main__":
    intervals = []
    while line := next(sys.stdin).strip():
        a, _, b = line.partition("-")
        intervals.append([int(a), int(b)])

    available = []
    for line in sys.stdin:
        available.append(int(line.strip()))

    intervals = merge_intervals(intervals)
    print(count_fresh(intervals, available))
