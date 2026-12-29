"""Bucket sort for numeric values in the half-open interval [0, 1)."""
from typing import List

def bucket_sort(values: List[float]) -> List[float]:
    if any(value < 0 or value >= 1 for value in values):
        raise ValueError("all values must be in [0, 1)")
    n = len(values)
    if n < 2:
        return list(values)
    buckets = [[] for _ in range(n)]
    for value in values:
        buckets[int(value * n)].append(value)
    result = []
    for bucket in buckets:
        result.extend(sorted(bucket))
    return result
