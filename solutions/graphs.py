"""Graph traversal helpers using adjacency-list representations."""

from collections import deque


def breadth_first_search(graph: dict, start) -> list:
    """Return nodes in BFS order from start."""
    visited, order = {start}, []
    queue = deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order


def depth_first_search(graph: dict, start) -> list:
    """Return nodes in iterative DFS order from start."""
    visited, order, stack = set(), [], [start]
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        stack.extend(reversed(graph.get(node, [])))
    return order


def has_path(graph: dict, start, destination) -> bool:
    """Check whether destination is reachable from start."""
    return destination in breadth_first_search(graph, start)


def connected_components(graph: dict) -> list[list]:
    """Find connected components in an undirected adjacency-list graph."""
    visited, components = set(), []
    for node in graph:
        if node in visited:
            continue
        component = breadth_first_search(graph, node)
        visited.update(component)
        components.append(component)
    return components
