"""Prim's minimum spanning tree algorithm using a min-heap."""

import heapq


def minimum_spanning_tree(vertex_count: int, edges: list, start: int = 0):
    """Return (total_weight, selected_edges) for a connected undirected graph.

    Edges are (u, v, weight). Raise ValueError for invalid or disconnected input.
    """
    if vertex_count < 0:
        raise ValueError("vertex_count cannot be negative")
    if vertex_count == 0:
        return 0, []
    if not 0 <= start < vertex_count:
        raise ValueError("start vertex out of range")
    graph = [[] for _ in range(vertex_count)]
    for u, v, weight in edges:
        if not (0 <= u < vertex_count and 0 <= v < vertex_count):
            raise ValueError("edge endpoint out of range")
        graph[u].append((weight, v))
        graph[v].append((weight, u))
    visited = {start}
    heap = [(weight, start, neighbor) for weight, neighbor in graph[start]]
    heapq.heapify(heap)
    selected, total = [], 0
    while heap and len(visited) < vertex_count:
        weight, source, node = heapq.heappop(heap)
        if node in visited:
            continue
        visited.add(node)
        selected.append((source, node, weight))
        total += weight
        for next_weight, neighbor in graph[node]:
            if neighbor not in visited:
                heapq.heappush(heap, (next_weight, node, neighbor))
    if len(visited) != vertex_count:
        raise ValueError("graph is disconnected; no spanning tree exists")
    return total, selected
