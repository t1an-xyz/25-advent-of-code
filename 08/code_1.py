"""2025 Advent of Code Day 8 Part 1."""

import heapq
from dataclasses import dataclass
from typing import Annotated
from functools import reduce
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


def connect(reps: list[Node], i: int, j: int):
    """
    Connect nodes i and j.

    Update size of representativeto be the new length of circuit.
    """
    i_rep = find_rep(reps, i)
    j_rep = find_rep(reps, j)
    if i_rep == j_rep:
        # already in the same circuit, do nothing
        return
    reps[i_rep].parent = j_rep
    reps[i].parent = j_rep
    # update the size of new rep
    reps[j_rep].size += reps[i_rep].size


def three_largest_circuits(nodes: list[tuple[int, int, int]], n: int) -> int:
    """Return product of three largest circuits after making n connections."""
    shortest_edges: list[tuple[float, int, int]] = []
    # get n shortest edges
    for i, node1 in enumerate(nodes):
        for j in range(i + 1, len(nodes)):
            node2 = nodes[j]
            dist = sum((t - s) ** 2 for s, t in zip(node1, node2))
            if len(shortest_edges) < n:
                heapq.heappush_max(shortest_edges, (dist, i, j))
            elif dist < shortest_edges[0][0]:
                heapq.heappop_max(shortest_edges)
                heapq.heappush_max(shortest_edges, (dist, i, j))

    reps = [Node(i) for i in range(len(nodes))]
    heapq.heapify(shortest_edges)

    for _, i, j in (
        heapq.heappop(shortest_edges) for _ in range(len(shortest_edges))
    ):
        connect(reps, i, j)

    longest_circuits = heapq.nlargest(
        3, (rep.size for i, rep in enumerate(reps) if i == rep.parent)
    )

    return reduce(lambda x, y: x * y, longest_circuits, initial=1)


if __name__ == "__main__":
    if len(sys.argv) != 2 or not sys.argv[1].isdecimal:
        print("Usage: python3 code_1.py NUM_CONNECTIONS")
        sys.exit(1)

    points: list[tuple[int, int, int]] = []
    for line in sys.stdin:
        points.append(tuple(map(int, line.strip().split(","))))  # type: ignore
    print(three_largest_circuits(points, int(sys.argv[1])))
