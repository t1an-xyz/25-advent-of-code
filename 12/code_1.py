"""2025 Advent of Code Day 12 Part 1."""

import sys


def parse_shape(string: str) -> int:
    """Return the size of each shape."""
    out = 0
    for c in string:
        if c == "#":
            out += 1
    return out


def main():
    """Main function."""
    *shapes_portion, trees = sys.stdin.read().split("\n\n")
    shapes = []
    for s in shapes_portion:
        shapes.append(parse_shape(s))
    print(shapes)

    count = 0
    for tree in trees.splitlines():
        dims, _, data = tree.strip().partition(": ")
        w, h = map(int, dims.split("x"))
        num_presents = map(int, data.split())
        lower_bound = sum(v * shapes[i] for i, v in enumerate(num_presents))

        # If the lower bound on space requires is too high, then it definitely
        # can't fit. The lower bound is the area of the shapes, without
        # accounting for valid arrangements o the shape.

        # It turns out that the lower bound is sufficient to solve the puzzle
        if lower_bound < w * h:
            count += 1
    print(count)


if __name__ == "__main__":
    main()
