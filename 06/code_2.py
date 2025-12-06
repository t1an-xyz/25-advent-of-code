"""2025 Advent of Code Day 6 Part 2."""

import sys
from functools import reduce


def compute_one(nums: list[int], operation: str) -> int:
    """Computes a single problem."""
    if operation == "+":
        return sum(nums)
    return reduce(lambda x, y: x * y, nums)


def main():
    """Solve the problem."""
    lines: list[str] = []
    for line in sys.stdin:
        lines.append(line.rstrip("\n"))

    ans = 0
    nums: list[int] = []
    operation = ""
    for c in range(len(lines[0])):
        curr_num = ""
        for line in lines:
            if line[c] == " ":
                continue

            if line[c] == "*":
                operation = "*"
            elif line[c] == "+":
                operation = "+"
            else:
                curr_num += line[c]

        if not curr_num:
            # if separator, compute and reset
            ans += compute_one(nums, operation)
            nums = []
            operation = ""
        else:
            nums.append(int(curr_num))

    if nums:
        ans += compute_one(nums, operation)
    print(ans)


if __name__ == "__main__":
    main()
