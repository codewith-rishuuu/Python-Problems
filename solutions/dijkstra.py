"""Dijkstra shortest paths for graphs with non-negative edge weights."""
import heapq

def dijkstra(graph, source):
    distances = {node: float("inf") for node in graph}
    for neighbors in graph.values():
        for node, _ in neighbors:
            distances.setdefault(node, float("inf"))
    if source not in distances:
        raise KeyError("source is not present in graph")
    distances[source] = 0
    heap = [(0, source)]
    while heap:
        distance, node = heapq.heappop(heap)
        if distance != distances[node]:
            continue
        for neighbor, weight in graph.get(node, ()):
            if weight < 0:
                raise ValueError("Dijkstra requires non-negative weights")
            candidate = distance + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                heapq.heappush(heap, (candidate, neighbor))
    return distances
