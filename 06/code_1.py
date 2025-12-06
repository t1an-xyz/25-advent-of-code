"""2025 Advent of Code Day 6 Part 1."""

import sys
from functools import reduce


def main():
    """Solve the problem."""
    matrix = []
    for line in sys.stdin:
        matrix.append(line.strip().split())

    ans = 0
    for c in range(len(matrix[0])):
        if matrix[-1][c] == "*":
            ans += reduce(
                lambda x, y: x * y,
                (int(matrix[i][c]) for i in range(len(matrix) - 1)),
                initial=1,
            )
        else:
            ans += sum(int(matrix[i][c]) for i in range(len(matrix) - 1))

    print(ans)


if __name__ == "__main__":
    main()
