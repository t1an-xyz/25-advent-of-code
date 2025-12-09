"""2025 Advent of Code Day 9 Part 1."""

import sys


def largest_rect(corners: list[tuple[int, int]]) -> int:
    """Return the area of the largest rectangle."""

    best_area = 0
    for i, (x1, y1) in enumerate(corners):
        for j in range(i + 1, len(corners)):
            x2, y2 = corners[j]
            curr_area = (abs(x2 - x1) + 1) * (abs(y2 - y1) + 1)
            best_area = max(curr_area, best_area)

    return best_area


if __name__ == "__main__":
    points = [tuple(map(int, line.strip().split(","))) for line in sys.stdin]
    print(largest_rect(points))  # type: ignore
