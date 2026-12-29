"""Tarjan articulation points for an undirected simple graph."""


def articulation_points(vertex_count: int, edges: list) -> list:
    """Return sorted vertices whose removal increases component count.

    Vertices are numbered 0..vertex_count-1. Parallel edges are not supported.
    """
    if vertex_count < 0:
        raise ValueError("vertex_count must be non-negative")
    graph = [[] for _ in range(vertex_count)]
    for u, v in edges:
        if not (0 <= u < vertex_count and 0 <= v < vertex_count):
            raise ValueError("edge endpoint out of range")
        graph[u].append(v); graph[v].append(u)
    discovery = [-1] * vertex_count
    low = [0] * vertex_count
    result, clock = set(), 0
    def dfs(node, parent):
        nonlocal clock
        discovery[node] = low[node] = clock
        clock += 1
        children = 0
        for neighbor in graph[node]:
            if neighbor == parent:
                continue
            if discovery[neighbor] == -1:
                children += 1
                dfs(neighbor, node)
                low[node] = min(low[node], low[neighbor])
                if parent != -1 and low[neighbor] >= discovery[node]:
                    result.add(node)
            else:
                low[node] = min(low[node], discovery[neighbor])
        if parent == -1 and children > 1:
            result.add(node)
    for node in range(vertex_count):
        if discovery[node] == -1:
            dfs(node, -1)
    return sorted(result)
