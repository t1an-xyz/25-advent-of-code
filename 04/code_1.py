import sys

arr = []

for line in sys.stdin:
    arr.append(line.strip())

can_access = 0

for r in range(len(arr)):
    for c in range(len(arr)):
        if arr[r][c] == ".":
            continue
        num_rolls = 0
        for new_r in range(r - 1, r + 2):
            if num_rolls >= 4:
                break
            if new_r < 0 or new_r >= len(arr):
                continue
            for new_c in range(c - 1, c + 2):
                if num_rolls >= 4:
                    break

                if new_r == r and new_c == c:
                    continue
                if 0 <= new_c < len(arr[r]):
                    num_rolls += arr[new_r][new_c] == "@"

        can_access += num_rolls < 4


print(can_access)
