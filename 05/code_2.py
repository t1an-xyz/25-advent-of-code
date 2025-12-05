"""Day 5 Part 1."""

import sys
from functools import reduce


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


if __name__ == "__main__":
    intervals = []
    while line := next(sys.stdin).strip():
        a, _, b = line.partition("-")
        intervals.append([int(a), int(b)])

    intervals = merge_intervals(intervals)

    print(reduce(lambda x, r: x + r[1] - r[0] + 1, intervals, initial=0))
