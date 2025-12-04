import sys
from collections import deque


def get_neighboring_rolls(
    arr: list[list[str]], r: int, c: int
) -> list[tuple[int, int]]:
    """Return the positions of neighboring rolls."""
    out = []
    for new_r in range(r - 1, r + 2):
        if new_r < 0 or new_r >= len(arr):
            continue
        for new_c in range(c - 1, c + 2):
            if new_r == r and new_c == c:
                continue
            if 0 <= new_c < len(arr[r]) and arr[new_r][new_c] == "@":
                out.append((new_r, new_c))
    return out


def remove_rolls(arr: list[list[str]]) -> int:
    """Return the number of rolls that can be removed."""
    q = deque[tuple[int, int]]()
    num_removed = 0
    for r in range(len(arr)):
        for c in range(len(arr[r])):
            if arr[r][c] != "@":
                continue

            neighbors = get_neighboring_rolls(arr, r, c)
            if len(neighbors) < 4:
                arr[r][c] = "."
                q.extend(neighbors)
                num_removed += 1

    while q:
        r, c = q.popleft()
        if arr[r][c] != "@":
            continue
        neighbors = get_neighboring_rolls(arr, r, c)
        if len(neighbors) < 4:
            arr[r][c] = "."
            q.extend(neighbors)
            num_removed += 1

    return num_removed


if __name__ == "__main__":
    grid = []
    for line in sys.stdin:
        grid.append([x for x in line.strip()])

    print(remove_rolls(grid))
    # for row in grid:
    #     print(row)
