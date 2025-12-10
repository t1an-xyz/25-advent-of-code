"""
2025 Advent of Code Day 10 Part 2.

Model the problem as a system of linear equations.
"""

import sys
from z3 import Int, Optimize, Sum, sat


def solve_machine(buttons: list[list[int]], target: list[int]) -> int:
    """Return the minimal number of button presses to reach the target."""
    x = [Int(f"x_{i}") for i in range(len(buttons))]
    opt = Optimize()

    for var in x:
        opt.add(var >= 0)

    for row in range(len(target)):
        row_sum = Sum(
            [x[col] * buttons[col][row] for col in range(len(buttons))]
        )
        opt.add(row_sum == target[row])

    opt.minimize(Sum(x))

    if opt.check() == sat:
        model = opt.model()
        return sum(model[v].as_long() for v in x)  # type: ignore
    return -1


def button_to_list(num_btns: int, b: str) -> list[int]:
    """Convert a button to a binary list."""
    arr = map(int, b.strip("()").split(","))
    out = [0] * num_btns
    for i in arr:
        out[i] = 1
    return out


if __name__ == "__main__":
    total = 0
    for line in sys.stdin:
        data = line.strip().split()
        t = list(map(int, data[-1].strip("{}").split(",")))
        btns = [
            button_to_list(len(t), data[i]) for i in range(1, len(data) - 1)
        ]
        total += solve_machine(btns, t)
    print(total)
