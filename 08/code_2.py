"""2025 Advent of Code Day 8 Part 2."""

import heapq
from dataclasses import dataclass
from typing import Annotated
import sys


@dataclass
class Node:
    """A node in the graph."""

    parent: int
    size: Annotated[int, "Size of circuit"] = 1


def find_rep(reps: list[Node], i: int) -> int:
    """Return the representative of i with path compression."""
    if reps[i].parent == i:
        return i
    rep = find_rep(reps, reps[i].parent)
    reps[i].parent = rep
    return rep


def connect(reps: list[Node], i: int, j: int) -> int:
    """
    Connect nodes i and j and return the size of the new circuit.
    """
    i_rep = find_rep(reps, i)
    j_rep = find_rep(reps, j)
    if i_rep == j_rep:
        # already in the same circuit, do nothing
        return reps[i_rep].size
    reps[i_rep].parent = j_rep
    reps[i].parent = j_rep
    # update the size of new rep
    reps[j_rep].size += reps[i_rep].size
    return reps[j_rep].size


def last_connection(nodes: list[tuple[int, int, int]]) -> int:
    """
    Return product of the X coordinates of the last connection to make an MST.

    Return -1 if no MST is possible.
    """
    shortest_edges: list[tuple[float, int, int]] = []
    # get n shortest edges
    for i, node1 in enumerate(nodes):
        for j in range(i + 1, len(nodes)):
            node2 = nodes[j]
            # squared distance to avoid expensive square root
            dist = sum((t - s) ** 2 for s, t in zip(node1, node2))
            heapq.heappush(shortest_edges, (dist, i, j))

    reps = [Node(i) for i in range(len(nodes))]

    for _, i, j in (
        heapq.heappop(shortest_edges) for _ in range(len(shortest_edges))
    ):
        if connect(reps, i, j) == len(nodes):
            return nodes[i][0] * nodes[j][0]
    return -1


if __name__ == "__main__":
    points: list[tuple[int, int, int]] = []
    for line in sys.stdin:
        points.append(tuple(map(int, line.strip().split(","))))  # type: ignore

    print(last_connection(points))
