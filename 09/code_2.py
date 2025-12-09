"""
2025 Advent of Code Day 9 Part 2.

Disclaimer: I used AI to find this solution.
"""

import sys


def find_largest_rect(points: list[tuple[int, int]]) -> int:
    """Return the area of the largest rectangle whose inside the polgyon."""

    def intervals_overlap(a1, a2, b1, b2) -> bool:
        return max(min(a1, a2), min(b1, b2)) < min(max(a1, a2), max(b1, b2))

    def is_center_inside(sx, sy, ex, ey) -> bool:
        cx = (sx + ex) / 2
        cy = (sy + ey) / 2

        intersections = 0
        for i, p1 in enumerate(points):
            p2 = points[(i + 1) % len(points)]

            if p1[0] == p2[0]:
                x_edge = p1[0]
                y_min, y_max = min(p1[1], p2[1]), max(p1[1], p2[1])

                if x_edge > cx:
                    if y_min <= cy <= y_max:
                        intersections += 1
        return intersections % 2 == 1

    def boundary_intersects(rx1, ry1, rx2, ry2) -> bool:
        sx, ex = min(rx1, rx2), max(rx1, rx2)
        sy, ey = min(ry1, ry2), max(ry1, ry2)

        for i, p1 in enumerate(points):
            p2 = points[(i + 1) % len(points)]
            if p1[0] == p2[0]:
                x_edge = p1[0]
                if sx < x_edge < ex:
                    if intervals_overlap(p1[1], p2[1], sy, ey):
                        return True
            else:
                y_edge = p1[1]
                if sy < y_edge < ey:
                    if intervals_overlap(p1[0], p2[0], sx, ex):
                        return True
        return False

    best_area = 0
    for i, p1 in enumerate(points):
        for j in range(i + 1, len(points)):
            p2 = points[j]

            current_area = (abs(p1[0] - p2[0]) + 1) * (abs(p1[1] - p2[1]) + 1)
            if current_area <= best_area:
                continue

            if not is_center_inside(p1[0], p1[1], p2[0], p2[1]):
                continue

            if boundary_intersects(p1[0], p1[1], p2[0], p2[1]):
                continue

            best_area = current_area

    return best_area


if __name__ == "__main__":
    shape = [tuple(map(int, line.strip().split(","))) for line in sys.stdin]
    print(find_largest_rect(shape))  # type: ignore
