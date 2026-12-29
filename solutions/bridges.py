"""Find bridges (critical edges) in an undirected graph."""
from typing import Dict, Iterable, List, Tuple, Hashable

def find_bridges(graph: Dict[Hashable, Iterable[Hashable]]) -> List[Tuple[Hashable, Hashable]]:
    discovery, low, bridges = {}, {}, []
    timer = [0]

    def dfs(node, parent):
        discovery[node] = low[node] = timer[0]
        timer[0] += 1
        for neighbor in graph.get(node, ()):
            if neighbor == parent:
                continue
            if neighbor not in discovery:
                dfs(neighbor, node)
                low[node] = min(low[node], low[neighbor])
                if low[neighbor] > discovery[node]:
                    bridges.append((node, neighbor))
            else:
                low[node] = min(low[node], discovery[neighbor])

    nodes = set(graph)
    for neighbors in graph.values():
        nodes.update(neighbors)
    for node in nodes:
        if node not in discovery:
            dfs(node, None)
    return bridges
