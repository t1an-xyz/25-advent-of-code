"""2025 Advent of Code Day 11 Part 2."""

import sys


def num_paths_between(
    graph: dict[str, list[str]],
    start: str,
    end: str,
    memo: dict[str, int] | None = None,
) -> int:
    """
    Find the number of paths from start node to end node.

    Assumes graph is a DAG.
    """
    if memo is None:
        memo = {}
    if start in memo:
        return memo[start]
    if start == end:
        memo[start] = 1
        return 1
    count = 0
    for neighbor in graph[start]:
        count += num_paths_between(graph, neighbor, end, memo)
    memo[start] = count
    return count


def main():
    """Main function."""
    graph: dict[str, list[str]] = {}
    for line in sys.stdin:
        curr, _, s_neighbors = line.strip().partition(": ")
        neighbors = s_neighbors.split()
        graph[curr] = neighbors
    graph["out"] = []

    num_paths = (
        num_paths_between(graph, "svr", "fft")
        * num_paths_between(graph, "fft", "dac")
        * num_paths_between(graph, "dac", "out")
    )
    num_paths += (
        num_paths_between(graph, "svr", "dac")
        * num_paths_between(graph, "dac", "fft")
        * num_paths_between(graph, "fft", "out")
    )
    print(num_paths)


if __name__ == "__main__":
    main()
