"""Bipartite graph checking using breadth-first coloring."""
from collections import deque
from typing import Dict, Hashable, Iterable

def is_bipartite(graph: Dict[Hashable, Iterable[Hashable]]) -> bool:
    colors = {}
    for start in graph:
        if start in colors:
            continue
        colors[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for neighbor in graph.get(node, ()):
                if neighbor not in colors:
                    colors[neighbor] = 1 - colors[node]
                    queue.append(neighbor)
                elif colors[neighbor] == colors[node]:
                    return False
    return True
