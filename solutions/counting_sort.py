"""Stable counting sort for integer values."""
from typing import List

def counting_sort(values: List[int]) -> List[int]:
    """Sort integers, including negative values, without modifying input."""
    if not values:
        return []
    low, high = min(values), max(values)
    counts = [0] * (high - low + 1)
    for value in values:
        counts[value - low] += 1
    result = []
    for offset, count in enumerate(counts):
        result.extend([offset + low] * count)
    return result
