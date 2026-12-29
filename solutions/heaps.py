"""Heap-based utilities backed by Python's heapq module."""

import heapq


def kth_largest(values: list[int], k: int) -> int:
    """Return the kth largest value, counting duplicates."""
    if k < 1 or k > len(values):
        raise ValueError("k must be between 1 and the number of values")
    return heapq.nlargest(k, values)[-1]


def merge_k_sorted(lists: list[list[int]]) -> list[int]:
    """Merge sorted lists into one sorted list."""
    heap = []
    for list_index, values in enumerate(lists):
        if values:
            heapq.heappush(heap, (values[0], list_index, 0))
    result = []
    while heap:
        value, list_index, element_index = heapq.heappop(heap)
        result.append(value)
        next_index = element_index + 1
        if next_index < len(lists[list_index]):
            heapq.heappush(heap, (lists[list_index][next_index],
                                  list_index, next_index))
    return result


def top_k_frequent(values: list[int], k: int) -> list[int]:
    """Return up to k most frequent values."""
    if k < 0:
        raise ValueError("k must be non-negative")
    counts = {}
    for value in values:
        counts[value] = counts.get(value, 0) + 1
    return [value for value, _ in heapq.nlargest(
        k, counts.items(), key=lambda item: (item[1], -item[0])
    )]
