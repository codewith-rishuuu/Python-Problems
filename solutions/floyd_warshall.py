"""All-pairs shortest paths using Floyd-Warshall."""
def floyd_warshall(matrix):
    distance = [row[:] for row in matrix]
    n = len(distance)
    if any(len(row) != n for row in distance):
        raise ValueError("matrix must be square")
    for middle in range(n):
        for start in range(n):
            for end in range(n):
                if distance[start][middle] != float("inf") and distance[middle][end] != float("inf"):
                    distance[start][end] = min(
                        distance[start][end],
                        distance[start][middle] + distance[middle][end]
                    )
    return distance
