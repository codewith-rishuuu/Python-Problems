"""Kosaraju's algorithm for strongly connected components."""
from typing import Dict, Iterable, List, Hashable

def strongly_connected_components(graph: Dict[Hashable, Iterable[Hashable]]) -> List[List[Hashable]]:
    nodes = set(graph)
    for neighbors in graph.values():
        nodes.update(neighbors)
    visited, order = set(), []

    def visit(node):
        visited.add(node)
        for nxt in graph.get(node, ()):
            if nxt not in visited:
                visit(nxt)
        order.append(node)

    for node in nodes:
        if node not in visited:
            visit(node)

    reverse = {node: [] for node in nodes}
    for node, neighbors in graph.items():
        for nxt in neighbors:
            reverse[nxt].append(node)

    visited.clear()
    components = []
    def collect(node, component):
        visited.add(node)
        component.append(node)
        for nxt in reverse[node]:
            if nxt not in visited:
                collect(nxt, component)

    for node in reversed(order):
        if node not in visited:
            component = []
            collect(node, component)
            components.append(component)
    return components
