"""Bellman-Ford shortest paths with reachable negative-cycle detection."""
def bellman_ford(vertices, edges, source):
    distance = {vertex: float("inf") for vertex in vertices}
    if source not in distance:
        raise KeyError("source is not in vertices")
    distance[source] = 0
    for _ in range(max(0, len(distance) - 1)):
        changed = False
        for start, end, weight in edges:
            if distance[start] != float("inf") and distance[start] + weight < distance[end]:
                distance[end] = distance[start] + weight
                changed = True
        if not changed:
            break
    for start, end, weight in edges:
        if distance[start] != float("inf") and distance[start] + weight < distance[end]:
            raise ValueError("reachable negative-weight cycle")
    return distance
