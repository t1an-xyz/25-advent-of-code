"""
2025 Advent of Code Day 11 Part 1.
"""

import sys
from dataclasses import dataclass


@dataclass
class Node:
    """A node in the graph."""

    edges: list[str]
    paths_to_end: int = 0


def count_paths(graph: dict[str, Node], start: str) -> int:
    """
    Return number of paths from start to the end.

    Assumes that the graph is a DAG, and all paths eventually
    end at the same node.
    """
    curr = graph[start]
    if curr.paths_to_end > 0:
        return curr.paths_to_end
    if not curr.edges:
        curr.paths_to_end = 1
        return 1
    for neighbor in curr.edges:
        curr.paths_to_end += count_paths(graph, neighbor)

    return curr.paths_to_end


def main():
    """Main function."""
    graph: dict[str, Node] = {}
    for line in sys.stdin:
        curr, _, s_neighbors = line.strip().partition(": ")
        neighbors = s_neighbors.split()
        graph[curr] = Node(neighbors)

    graph["out"] = Node([])
    print(count_paths(graph, "you"))


if __name__ == "__main__":
    main()
