import math

line = input()
ranges = list(map(lambda s: list(map(int, s.split("-"))), line.split(",")))

ranges.sort(key=lambda r: r[1])

total = 0

for r in ranges:
    low, high = r
    low_s, high_s = str(low), str(high)
    prefix_start = 10 ** (math.ceil(len(low_s) / 2) - 1)
    for prefix in range(
        prefix_start, int(high_s[: math.ceil(len(high_s) / 2)]) + 1
    ):
        n = int(str(prefix) * 2)
        if low <= n <= high:
            total += n
        elif n > high:
            break

print(total)
