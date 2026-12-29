"""Kruskal's minimum spanning tree algorithm."""

from solutions.union_find import DisjointSet


def minimum_spanning_tree(vertex_count: int, edges: list):
    """Return (total_weight, selected_edges) for an undirected weighted graph.

    Edges are (weight, u, v). Raise ValueError if the graph is disconnected.
    """
    if vertex_count < 0:
        raise ValueError("vertex_count cannot be negative")
    if vertex_count == 0:
        return 0, []
    if vertex_count == 1:
        return 0, []
    ordered = sorted(edges, key=lambda edge: edge[0])
    sets = DisjointSet(vertex_count)
    chosen, total = [], 0
    for weight, u, v in ordered:
        if not (0 <= u < vertex_count and 0 <= v < vertex_count):
            raise ValueError("edge endpoint out of range")
        if sets.find(u) != sets.find(v):
            sets.union(u, v)
            chosen.append((weight, u, v))
            total += weight
            if len(chosen) == vertex_count - 1:
                return total, chosen
    raise ValueError("graph is disconnected; no spanning tree exists")
