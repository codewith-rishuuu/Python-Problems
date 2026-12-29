"""Topological ordering for directed acyclic graphs."""

from collections import deque


def topological_sort(graph: dict) -> list:
    """Return a topological order or raise ValueError if a cycle exists."""
    nodes = set(graph)
    for neighbors in graph.values():
        nodes.update(neighbors)
    indegree = {node: 0 for node in nodes}
    for neighbors in graph.values():
        for neighbor in neighbors:
            indegree[neighbor] += 1
    queue = deque(node for node in nodes if indegree[node] == 0)
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph.get(node, []):
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)
    if len(order) != len(nodes):
        raise ValueError("graph contains a directed cycle")
    return order
