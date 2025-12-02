import math


def is_in_ranges(num: int, ranges: list[list[int]]) -> bool:
    """Check if num is in any of the ranges using binary search."""
    l, r = 0, len(ranges)
    while l < r:
        mid = (l + r) // 2
        if ranges[mid][0] <= num <= ranges[mid][1]:
            return True
        elif num < ranges[mid][0]:
            r = mid
        else:
            l = mid + 1
    return False

if __name__ == "__main__":
    line = input().strip()
    ranges = list(map(lambda s: list(map(int, s.split("-"))), line.split(",")))
    ranges.sort(key=lambda r: r[0])
    high = ranges[-1][1]
    high_s = str(high)

    total = 0

    ub_prefix = int(high_s[: math.ceil(len(high_s) / 2)])

    checked = set()
    for i in range(1, ub_prefix + 1):
        reps = 2
        segment = str(i)
        while (n := int(segment * reps)) <= high:
            reps += 1
            if n in checked:
                continue
            total += n if is_in_ranges(n, ranges) else 0
            checked.add(n)

    print(total)
